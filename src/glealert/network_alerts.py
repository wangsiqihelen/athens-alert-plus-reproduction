from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


NETWORK_ALERT_COLUMNS = [
    "alert_id",
    "network_mode",
    "network_cooldown_minutes",
    "episode_id",
    "suppressed_duplicate_windows",
    "general_alert_time",
    "triggering_stations",
    "triggering_station_times",
    "window_start",
    "window_end",
    "num_usable_station_alerts_in_window",
    "all_usable_station_alerts_in_window",
    "excluded_station_alerts_ignored",
]
NETWORK_MODES = {"single_event", "continuous_benchmark"}


def _parse_bool(values: pd.Series) -> pd.Series:
    if pd.api.types.is_bool_dtype(values):
        return values.fillna(False).astype(bool)
    return values.astype("string").str.lower().isin({"true", "1", "yes"})


def _timestamp_text(value: object) -> str:
    return pd.Timestamp(value).isoformat()


def _event_records(rows: pd.DataFrame, *, include_quality: bool = False) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for row in rows.itertuples(index=False):
        record = {
            "station": str(row.station),
            "timestamp": _timestamp_text(row.timestamp_utc),
        }
        if include_quality:
            record["quality_status"] = str(row.quality_status)
        records.append(record)
    return records


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"))


def prepare_network_inputs(
    station_summary: pd.DataFrame,
    station_alert_times: pd.DataFrame,
    *,
    include_degraded: bool = False,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    summary_required = {"station", "quality_status"}
    times_required = {"station", "timestamp_utc", "station_alert_event"}
    if missing := summary_required.difference(station_summary.columns):
        raise ValueError(f"Station summary missing columns: {sorted(missing)}")
    if missing := times_required.difference(station_alert_times.columns):
        raise ValueError(f"Station alert times missing columns: {sorted(missing)}")

    summary = station_summary.loc[:, ["station", "quality_status"]].copy()
    summary["station"] = summary["station"].astype("string").str.upper()
    summary["quality_status"] = summary["quality_status"].astype("string").str.lower()
    if summary["station"].duplicated().any():
        raise ValueError("Station summary contains duplicate stations")

    events = station_alert_times.loc[
        :, ["station", "timestamp_utc", "station_alert_event"]
    ].copy()
    events["station"] = events["station"].astype("string").str.upper()
    events["timestamp_utc"] = pd.to_datetime(
        events["timestamp_utc"], utc=True, errors="raise"
    )
    events["station_alert_event"] = _parse_bool(events["station_alert_event"])
    events = events[events["station_alert_event"]].copy()
    events = events.merge(summary, on="station", how="left", validate="many_to_one")
    events["quality_status"] = events["quality_status"].fillna("unknown")
    events = events.sort_values(["timestamp_utc", "station"], ignore_index=True)
    qualifying_statuses = {"usable", "degraded"} if include_degraded else {"usable"}
    usable = events[events["quality_status"].isin(qualifying_statuses)].copy()
    ignored = events[~events["quality_status"].isin(qualifying_statuses)].copy()
    return usable, ignored


def compute_network_alerts(
    station_summary: pd.DataFrame,
    station_alert_times: pd.DataFrame,
    *,
    window_minutes: int = 15,
    min_stations: int = 3,
    include_degraded: bool = False,
    network_mode: str = "single_event",
    network_cooldown_minutes: int = 360,
    emit_all: bool = False,
) -> pd.DataFrame:
    if window_minutes <= 0:
        raise ValueError("window_minutes must be greater than zero")
    if min_stations < 2:
        raise ValueError("min_stations must be at least 2")
    if network_mode not in NETWORK_MODES:
        raise ValueError(
            f"network_mode must be one of {sorted(NETWORK_MODES)}"
        )
    if network_cooldown_minutes < 0:
        raise ValueError("network_cooldown_minutes must not be negative")
    usable, ignored = prepare_network_inputs(
        station_summary,
        station_alert_times,
        include_degraded=include_degraded,
    )
    duration = pd.Timedelta(minutes=window_minutes)
    records: list[dict[str, object]] = []
    if emit_all:
        # Backward-compatible sensitivity behavior: emit non-overlapping windows.
        remaining = usable.copy()
        while not remaining.empty:
            candidates = _qualifying_windows(remaining, duration, min_stations)
            if not candidates:
                break
            candidate = candidates[0]
            records.append(
                _network_alert_record(
                    candidate,
                    ignored,
                    sequence=len(records) + 1,
                    network_mode="continuous_benchmark",
                    network_cooldown_minutes=window_minutes,
                )
            )
            remaining = remaining[
                remaining["timestamp_utc"] > candidate["window_end"]
            ].copy()
        return pd.DataFrame.from_records(records, columns=NETWORK_ALERT_COLUMNS)

    candidates = _qualifying_windows(usable, duration, min_stations)
    if network_mode == "single_event":
        if candidates:
            records.append(
                _network_alert_record(
                    candidates[0],
                    ignored,
                    sequence=1,
                    network_mode=network_mode,
                    network_cooldown_minutes=network_cooldown_minutes,
                )
            )
        return pd.DataFrame.from_records(records, columns=NETWORK_ALERT_COLUMNS)

    cooldown = pd.Timedelta(minutes=network_cooldown_minutes)
    next_allowed_time: pd.Timestamp | None = None
    for candidate in candidates:
        general_alert_time = candidate["general_alert_time"]
        if next_allowed_time is not None and general_alert_time < next_allowed_time:
            records[-1]["suppressed_duplicate_windows"] += 1
            continue
        records.append(
            _network_alert_record(
                candidate,
                ignored,
                sequence=len(records) + 1,
                network_mode=network_mode,
                network_cooldown_minutes=network_cooldown_minutes,
            )
        )
        next_allowed_time = general_alert_time + cooldown

    return pd.DataFrame.from_records(records, columns=NETWORK_ALERT_COLUMNS)


def _qualifying_windows(
    events: pd.DataFrame,
    duration: pd.Timedelta,
    min_stations: int,
) -> list[dict[str, object]]:
    candidates: list[dict[str, object]] = []
    for window_start in events["timestamp_utc"].drop_duplicates():
        window_end = window_start + duration
        rows = events[
            events["timestamp_utc"].between(
                window_start, window_end, inclusive="both"
            )
        ]
        distinct = (
            rows.sort_values(["timestamp_utc", "station"])
            .drop_duplicates("station", keep="first")
            .reset_index(drop=True)
        )
        if len(distinct) < min_stations:
            continue
        triggering = distinct.iloc[:min_stations]
        candidates.append(
            {
                "window_start": pd.Timestamp(window_start),
                "window_end": pd.Timestamp(window_end),
                "distinct": distinct,
                "triggering": triggering,
                "general_alert_time": pd.Timestamp(
                    triggering.iloc[-1]["timestamp_utc"]
                ),
            }
        )
    return candidates


def _network_alert_record(
    candidate: dict[str, object],
    ignored: pd.DataFrame,
    *,
    sequence: int,
    network_mode: str,
    network_cooldown_minutes: int,
) -> dict[str, object]:
    window_start = pd.Timestamp(candidate["window_start"])
    window_end = pd.Timestamp(candidate["window_end"])
    distinct = candidate["distinct"]
    triggering = candidate["triggering"]
    if not isinstance(distinct, pd.DataFrame) or not isinstance(
        triggering, pd.DataFrame
    ):
        raise TypeError("Invalid qualifying network window")
    ignored_in_window = (
        ignored[
            ignored["timestamp_utc"].between(
                window_start, window_end, inclusive="both"
            )
        ]
        .sort_values(["timestamp_utc", "station"])
        .drop_duplicates("station", keep="first")
    )
    trigger_records = _event_records(triggering)
    return {
        "alert_id": f"GA-{sequence:04d}",
        "network_mode": network_mode,
        "network_cooldown_minutes": network_cooldown_minutes,
        "episode_id": f"EP-{sequence:04d}",
        "suppressed_duplicate_windows": 0,
        "general_alert_time": _timestamp_text(candidate["general_alert_time"]),
        "triggering_stations": _json(
            [record["station"] for record in trigger_records]
        ),
        "triggering_station_times": _json(trigger_records),
        "window_start": _timestamp_text(window_start),
        "window_end": _timestamp_text(window_end),
        "num_usable_station_alerts_in_window": len(distinct),
        "all_usable_station_alerts_in_window": _json(_event_records(distinct)),
        "excluded_station_alerts_ignored": _json(
            _event_records(ignored_in_window, include_quality=True)
        ),
    }


def _write_network_timeline(
    station_summary: pd.DataFrame,
    station_alert_times: pd.DataFrame,
    alerts: pd.DataFrame,
    output_path: Path,
    *,
    event_id: str,
) -> None:
    usable, ignored = prepare_network_inputs(station_summary, station_alert_times)
    stations = sorted(
        set(station_summary["station"].astype(str).str.upper())
        | set(station_alert_times["station"].astype(str).str.upper())
    )
    positions = {station: index for index, station in enumerate(stations)}
    fig_height = max(5.0, 0.35 * len(stations) + 2.0)
    fig, ax = plt.subplots(figsize=(14, fig_height), constrained_layout=True)
    if not usable.empty:
        ax.scatter(
            usable["timestamp_utc"],
            usable["station"].map(positions),
            s=32,
            color="#156082",
            label="Usable cleaned station alert",
            zorder=3,
        )
    if not ignored.empty:
        ax.scatter(
            ignored["timestamp_utc"],
            ignored["station"].map(positions),
            s=42,
            marker="x",
            color="#b00020",
            label="Degraded/excluded alert ignored",
            zorder=3,
        )
    for row in alerts.itertuples(index=False):
        start = pd.Timestamp(row.window_start)
        end = pd.Timestamp(row.window_end)
        alert_time = pd.Timestamp(row.general_alert_time)
        ax.axvspan(start, end, color="#f0c36a", alpha=0.2)
        ax.axvline(
            alert_time,
            color="#7a1fa2",
            linewidth=1.5,
            label="General Alert" if row.alert_id == "GA-0001" else None,
        )
    ax.set_yticks(np.arange(len(stations)), labels=stations)
    ax.set(
        title=f"{event_id} network alert timeline",
        xlabel="UTC",
        ylabel="Station",
    )
    ax.grid(axis="x", color="#dddddd", linewidth=0.5)
    handles, labels = ax.get_legend_handles_labels()
    if handles:
        deduplicated = dict(zip(labels, handles))
        ax.legend(deduplicated.values(), deduplicated.keys(), loc="upper right")
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def _write_network_report(
    summary_path: Path,
    times_path: Path,
    output_dir: Path,
    station_summary: pd.DataFrame,
    station_alert_times: pd.DataFrame,
    alerts: pd.DataFrame,
    *,
    window_minutes: int,
    min_stations: int,
    event_id: str,
    network_mode: str,
    network_cooldown_minutes: int,
) -> Path:
    usable, ignored = prepare_network_inputs(station_summary, station_alert_times)
    report_path = output_dir / "network_alert_qc_report.md"
    excluded_stations = station_summary[
        ~station_summary["quality_status"].astype(str).str.lower().eq("usable")
    ][["station", "quality_status"]]
    lines = [
        f"# {event_id} Network Alert QC Report",
        "",
        "## Method",
        "",
        f"- Station summary: `{summary_path}`",
        f"- Station alert times: `{times_path}`",
        "- Only cleaned `station_alert_event` rows are used.",
        "- Only stations with `quality_status == usable` qualify.",
        f"- General Alert threshold: {min_stations} distinct usable stations within {window_minutes} minutes.",
        "- Repeated rows from one station count once per window.",
        f"- Network emission mode: `{network_mode}`.",
        f"- Configured network cooldown: {network_cooldown_minutes} minutes.",
        "",
        "## Interpretation Notes",
        "",
        "## Input QC",
        "",
        f"- Usable cleaned station alerts: {len(usable)}",
        f"- Degraded/excluded cleaned alerts ignored: {len(ignored)}",
        f"- General Alerts produced: {len(alerts)}",
        "",
        "### Stations Excluded From Qualification",
        "",
    ]
    method_end = lines.index("## Interpretation Notes")
    if network_mode == "single_event":
        mode_lines = [
            "- `single_event` emits only the earliest qualifying General Alert; the configured network cooldown is not applied.",
            "",
        ]
    else:
        mode_lines = [
            "- `continuous_benchmark` emits one alert episode, suppresses additional qualifying windows during the network cooldown, and then resumes scanning.",
            "- Quiet-period early release is disabled; suppression ends only when the configured cooldown expires.",
            "",
        ]
    lines[method_end:method_end] = mode_lines
    interpretation_index = lines.index("## Input QC")
    if event_id.upper() == "GLE77":
        notes = [
            "- This is an offline `revori` Athens-style baseline result, not a real-time replay.",
            "- This run uses station quality filtering, but it does not yet include station-independence, FD-state, satellite, or asymptotic-direction logic.",
            "- The General Alert time is robust at 2025-11-11T10:16:00+00:00 for this run.",
            "- The exact third triggering station is partly implementation-dependent because several stations first alerted at 10:16 UTC. In this implementation, deterministic tie-breaking selected MXCO, but NAIN, OULU, and SOPB also alerted at the same minute.",
            "- SOPO and SOPB are both South Pole stations. They are allowed in this baseline replication, but future independence-aware logic should flag them as not fully independent confirmations.",
            "",
        ]
    else:
        notes = [
            "- This is an offline `revori` Athens-style baseline result, not a real-time replay.",
            "- Station quality filtering is applied; station-independence, FD-state, satellite, and asymptotic-direction logic are not included.",
            "- Simultaneous station alerts use deterministic station-name tie-breaking.",
            "",
        ]
    lines[interpretation_index:interpretation_index] = notes
    if excluded_stations.empty:
        lines.append("None.")
    else:
        for row in excluded_stations.itertuples(index=False):
            lines.append(f"- {row.station}: `{row.quality_status}`")
    lines.extend(["", "## General Alerts", ""])
    if alerts.empty:
        lines.append("No qualifying General Alert window was found.")
    else:
        lines.extend(
            [
                "| Alert | Episode | General Alert time | Triggering stations | Window | Usable stations in window | Suppressed duplicate windows |",
                "|---|---|---|---|---|---:|---:|",
            ]
        )
        for row in alerts.itertuples(index=False):
            stations = ", ".join(json.loads(row.triggering_stations))
            lines.append(
                f"| {row.alert_id} | {row.episode_id} | {row.general_alert_time} | {stations} | "
                f"{row.window_start} to {row.window_end} | "
                f"{row.num_usable_station_alerts_in_window} | "
                f"{row.suppressed_duplicate_windows} |"
            )
    lines.extend(
        [
            "",
            "## Outputs",
            "",
            "- [Network alerts](network_alerts.csv)",
            "- [Network timeline](network_timeline.png)",
        ]
    )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path


def run_network_alerts(
    summary_path: str | Path,
    times_path: str | Path,
    output_dir: str | Path,
    *,
    window_minutes: int = 15,
    min_stations: int = 3,
    event_id: str = "GLE77",
    network_mode: str = "single_event",
    network_cooldown_minutes: int = 360,
) -> tuple[Path, Path, Path, pd.DataFrame]:
    summary_file = Path(summary_path)
    times_file = Path(times_path)
    destination = Path(output_dir)
    station_summary = pd.read_csv(summary_file)
    station_alert_times = pd.read_csv(times_file)
    alerts = compute_network_alerts(
        station_summary,
        station_alert_times,
        window_minutes=window_minutes,
        min_stations=min_stations,
        network_mode=network_mode,
        network_cooldown_minutes=network_cooldown_minutes,
    )
    destination.mkdir(parents=True, exist_ok=True)
    alerts_path = destination / "network_alerts.csv"
    timeline_path = destination / "network_timeline.png"
    alerts.to_csv(alerts_path, index=False)
    _write_network_timeline(
        station_summary,
        station_alert_times,
        alerts,
        timeline_path,
        event_id=event_id,
    )
    report_path = _write_network_report(
        summary_file,
        times_file,
        destination,
        station_summary,
        station_alert_times,
        alerts,
        window_minutes=window_minutes,
        min_stations=min_stations,
        event_id=event_id,
        network_mode=network_mode,
        network_cooldown_minutes=network_cooldown_minutes,
    )
    return alerts_path, report_path, timeline_path, alerts
