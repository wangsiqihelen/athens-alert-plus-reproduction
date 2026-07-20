from __future__ import annotations

import hashlib
import json
import os
import shutil
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .alert_plus_config import load_alert_plus_config
from .canonical import (
    compute_canonical_network_states,
    compute_canonical_station_states,
)
from .station_alerts import load_station_alert_config, resolve_station_set


REPLAY_OUTPUT_COLUMNS = [
    "event_type",
    "station",
    "station_event_time",
    "server_issue_time",
    "data_latency_minutes",
    "go_back_n_minutes",
    "recomputed_from_time",
    "triggering_stations",
]


@dataclass(frozen=True)
class ReplayResult:
    events: pd.DataFrame
    station_states: pd.DataFrame
    network_states: pd.DataFrame


def _input_frame(frame: pd.DataFrame) -> pd.DataFrame:
    required = {"station", "timestamp_utc", "arrival_time_utc", "value"}
    if missing := required.difference(frame.columns):
        raise ValueError(f"Arrival replay input missing columns: {sorted(missing)}")
    data = frame.loc[:, ["station", "timestamp_utc", "arrival_time_utc", "value"]].copy()
    data["station"] = data["station"].astype("string").str.upper()
    data["timestamp_utc"] = pd.to_datetime(data["timestamp_utc"], utc=True, errors="raise")
    data["arrival_time_utc"] = pd.to_datetime(
        data["arrival_time_utc"], utc=True, errors="raise"
    )
    data["value"] = pd.to_numeric(data["value"], errors="coerce").astype("Float64")
    if data[["station", "timestamp_utc", "arrival_time_utc"]].duplicated().any():
        duplicate_groups = data.groupby(
            ["station", "timestamp_utc", "arrival_time_utc"], dropna=False
        )["value"].nunique(dropna=False)
        if (duplicate_groups > 1).any():
            raise ValueError("Conflicting duplicate arrivals are not deterministic")
        data = data.drop_duplicates(
            ["station", "timestamp_utc", "arrival_time_utc"], keep="last"
        )
    return data.sort_values(
        ["arrival_time_utc", "station", "timestamp_utc"], ignore_index=True
    )


def replay_arrival_stream(
    frame: pd.DataFrame,
    *,
    station_n_sigma: dict[str, float],
    go_back_n_minutes: int,
    baseline_minutes: int = 60,
    baseline_delay_minutes: int = 5,
    baseline_required_points: int = 60,
    standard_deviation_ddof: int = 1,
    station_alert_consecutive_points: int = 3,
    station_alert_hold_minutes: int = 15,
    network_alert_min_stations: int = 3,
    network_alert_window_minutes: int = 15,
) -> ReplayResult:
    """Replay observations in arrival order and issue newly discoverable alerts.

    The latest-arriving value wins for a station timestamp. Alerts whose event time is
    older than ``server_time - go_back_n_minutes`` are intentionally not issued.
    """
    if go_back_n_minutes < 0:
        raise ValueError("go_back_n_minutes must not be negative")
    data = _input_frame(frame)
    if data.empty:
        empty = pd.DataFrame(columns=REPLAY_OUTPUT_COLUMNS)
        return ReplayResult(empty, pd.DataFrame(), pd.DataFrame())
    unknown = set(data["station"].astype(str)).difference(
        station.upper() for station in station_n_sigma
    )
    if unknown:
        raise ValueError(f"Replay n_sigma missing for stations: {sorted(unknown)}")

    known: dict[tuple[str, pd.Timestamp], object] = {}
    missing_sentinel = object()
    emitted: set[tuple[str, str, pd.Timestamp]] = set()
    event_records: list[dict[str, object]] = []
    latest_station_states = pd.DataFrame()
    latest_network_states = pd.DataFrame()

    station_kwargs = {
        "station_n_sigma": station_n_sigma,
        "baseline_minutes": baseline_minutes,
        "baseline_delay_minutes": baseline_delay_minutes,
        "baseline_required_points": baseline_required_points,
        "standard_deviation_ddof": standard_deviation_ddof,
        "station_alert_consecutive_points": station_alert_consecutive_points,
        "station_alert_hold_minutes": station_alert_hold_minutes,
    }
    for arrival_time, arrivals in data.groupby(
        "arrival_time_utc", sort=True, observed=True
    ):
        server_time = pd.Timestamp(arrival_time)
        changed_times: list[pd.Timestamp] = []
        for row in arrivals.itertuples(index=False):
            key = (str(row.station), pd.Timestamp(row.timestamp_utc))
            value = pd.NA if pd.isna(row.value) else float(row.value)
            prior = known.get(key, missing_sentinel)
            unchanged = (
                prior is not missing_sentinel
                and (
                    (bool(pd.isna(prior)) and bool(pd.isna(value)))
                    or (
                        not bool(pd.isna(prior))
                        and not bool(pd.isna(value))
                        and float(prior) == float(value)
                    )
                )
            )
            if unchanged:
                continue
            known[key] = value
            changed_times.append(key[1])
        if not changed_times:
            continue
        known_frame = pd.DataFrame.from_records(
            [
                {"station": station, "timestamp_utc": timestamp, "value": value}
                for (station, timestamp), value in known.items()
            ]
        )
        latest_station_states = compute_canonical_station_states(
            known_frame, **station_kwargs
        )
        latest_network_states = compute_canonical_network_states(
            latest_station_states,
            min_stations=network_alert_min_stations,
            window_minutes=network_alert_window_minutes,
        )
        cutoff = server_time.floor("min") - pd.Timedelta(minutes=go_back_n_minutes)
        upper = server_time.floor("min")
        recomputed_from = min(changed_times)

        station_starts = latest_station_states[
            latest_station_states["station_alert_started"]
            & latest_station_states["timestamp_utc"].between(
                cutoff, upper, inclusive="both"
            )
        ].sort_values(["timestamp_utc", "station"])
        for start in station_starts.itertuples(index=False):
            event_time = pd.Timestamp(start.timestamp_utc)
            key = ("station_alert", str(start.station), event_time)
            if key in emitted:
                continue
            emitted.add(key)
            event_records.append(
                {
                    "event_type": "station_alert",
                    "station": str(start.station),
                    "station_event_time": event_time,
                    "server_issue_time": server_time,
                    "data_latency_minutes": float(
                        (server_time - event_time) / pd.Timedelta(minutes=1)
                    ),
                    "go_back_n_minutes": go_back_n_minutes,
                    "recomputed_from_time": recomputed_from,
                    "triggering_stations": "[]",
                }
            )

        network_starts = latest_network_states[
            latest_network_states["general_alert_started"]
            & latest_network_states["timestamp_utc"].between(
                cutoff, upper, inclusive="both"
            )
        ].sort_values("timestamp_utc")
        for start in network_starts.itertuples(index=False):
            event_time = pd.Timestamp(start.timestamp_utc)
            key = ("general_alert", "NETWORK", event_time)
            if key in emitted:
                continue
            emitted.add(key)
            event_records.append(
                {
                    "event_type": "general_alert",
                    "station": pd.NA,
                    "station_event_time": event_time,
                    "server_issue_time": server_time,
                    "data_latency_minutes": float(
                        (server_time - event_time) / pd.Timedelta(minutes=1)
                    ),
                    "go_back_n_minutes": go_back_n_minutes,
                    "recomputed_from_time": recomputed_from,
                    "triggering_stations": start.triggering_stations,
                }
            )

    events = pd.DataFrame.from_records(event_records, columns=REPLAY_OUTPUT_COLUMNS)
    if not events.empty:
        events = events.sort_values(
            ["server_issue_time", "event_type", "station_event_time", "station"],
            ignore_index=True,
            na_position="last",
        )
        if (events["server_issue_time"] < events["station_event_time"]).any():
            raise AssertionError("Replay issued an alert before its event time")
    return ReplayResult(events, latest_station_states, latest_network_states)


def _read_input(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".parquet":
        return pd.read_parquet(path)
    return pd.read_csv(path)


def run_alert_plus_replay(
    input_path: str | Path,
    config_path: str | Path,
    output_dir: str | Path,
    *,
    go_back_n_minutes: int,
    overwrite: bool = False,
) -> Path:
    source = Path(input_path)
    destination = Path(output_dir)
    if destination.exists() and not overwrite:
        raise FileExistsError(f"Replay output already exists: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp = destination.parent / f".{destination.name}.tmp-{uuid.uuid4().hex}"
    temp.mkdir(parents=True)
    config = load_alert_plus_config(config_path)
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)
    result = replay_arrival_stream(
        _read_input(source),
        station_n_sigma=station_set.station_n_sigma,
        go_back_n_minutes=go_back_n_minutes,
        baseline_minutes=config.algorithm.baseline_minutes,
        baseline_delay_minutes=config.algorithm.baseline_delay_minutes,
        baseline_required_points=config.algorithm.baseline_required_points,
        standard_deviation_ddof=config.algorithm.standard_deviation_ddof,
        station_alert_consecutive_points=config.algorithm.station_alert_consecutive_points,
        station_alert_hold_minutes=config.algorithm.station_alert_hold_minutes,
        network_alert_min_stations=config.algorithm.network_alert_min_stations,
        network_alert_window_minutes=config.algorithm.network_alert_window_minutes,
    )
    result.events.to_csv(temp / "replay_events.csv", index=False)
    result.station_states.to_parquet(temp / "station_states.parquet", index=False)
    result.network_states.to_parquet(temp / "network_states.parquet", index=False)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    manifest = {
        "status": "complete",
        "data_mode": "arrival_replay",
        "algorithm_mode": "canonical",
        "go_back_n_minutes": go_back_n_minutes,
        "input": str(source),
        "input_sha256": digest,
        "config_sha256": config.config_sha256,
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "real_time_replay_status": "arrival_data_supplied",
        "output_sha256": {
            path.name: hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted(temp.iterdir())
            if path.is_file()
        },
    }
    (temp / "run_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    backup: Path | None = None
    try:
        if destination.exists():
            backup = destination.parent / f".{destination.name}.backup-{uuid.uuid4().hex}"
            os.replace(destination, backup)
        os.replace(temp, destination)
        if backup is not None:
            shutil.rmtree(backup)
    except Exception:
        shutil.rmtree(temp, ignore_errors=True)
        if backup is not None and backup.exists() and not destination.exists():
            os.replace(backup, destination)
        raise
    return destination / "run_manifest.json"
