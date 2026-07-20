from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import uuid
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .alert_plus_compare import EventComparisonResult, compare_event_to_publication
from .alert_plus_config import (
    ALGORITHM_MODES,
    AlertPlusConfig,
    AlertPlusEvent,
    load_alert_plus_config,
    load_alert_plus_events,
    table_for_data_mode,
)
from .canonical import (
    compute_canonical_network_states,
    compute_canonical_station_states,
    general_alert_events,
    station_alert_intervals,
)
from .config import DataConfig, EventConfig, RunConfig
from .ingest import download_event
from .network_alerts import compute_network_alerts
from .n_sigma_audit import audit_n_sigma
from .station_alerts import (
    build_station_alert_summaries,
    compute_station_features,
    load_station_alert_config,
    resolve_station_set,
)


@dataclass(frozen=True)
class AlertPlusRunResult:
    output_dir: Path
    run_manifest: Path
    event_id: str
    data_mode: str
    algorithm_mode: str
    general_alert_time: str
    scientific_acceptance: str


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _source_sha256() -> str:
    digest = hashlib.sha256()
    source_root = Path(__file__).resolve().parent
    for path in sorted(source_root.glob("*.py")):
        digest.update(path.name.encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def _validate_relative_markdown_links(root: Path) -> None:
    pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for report in root.rglob("*.md"):
        for raw_target in pattern.findall(report.read_text(encoding="utf-8")):
            target = raw_target.split("#", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (report.parent / target).resolve().exists():
                raise ValueError(f"Broken relative report link in {report}: {raw_target}")


def _jsonable_config(config: AlertPlusConfig) -> dict[str, object]:
    return {
        "payload": config.payload,
        "station_config_payload": config.station_config_payload,
        "event_catalog_payload": config.event_catalog_payload,
        "spec_id": config.spec_id,
        "resolved_station_config": str(config.station_config),
        "resolved_event_catalog": str(config.event_catalog),
        "resolved_raw_dir": str(config.data.raw_dir),
        "config_sha256": config.config_sha256,
        "event_catalog_sha256": _sha256_file(config.event_catalog),
        "station_config_sha256": _sha256_file(config.station_config),
    }


def _build_ingest_config(
    config: AlertPlusConfig,
    event: AlertPlusEvent,
    stations: tuple[str, ...],
    data_mode: str,
    processed_root: Path,
) -> RunConfig:
    return RunConfig(
        run_id="input",
        event=EventConfig(
            name=event.event_id,
            start_utc=event.start_utc,
            end_utc=event.end_utc,
        ),
        data=DataConfig(
            base_url=config.data.base_url,
            tabchoice=table_for_data_mode(data_mode),
            dtype=config.data.dtype,
            tresolution=config.data.tresolution,
            yunits=config.data.yunits,
            display_null=config.data.display_null,
            chunk_hours=config.data.chunk_hours,
            raw_dir=config.data.raw_dir,
            processed_dir=processed_root,
        ),
        stations=stations,
    )


def _atomic_publish(temp_dir: Path, destination: Path, overwrite: bool) -> None:
    backup: Path | None = None
    if destination.exists():
        if not overwrite:
            raise FileExistsError(
                f"Output already exists: {destination}; pass --overwrite to replace it"
            )
        backup = destination.with_name(f".{destination.name}.backup-{uuid.uuid4().hex}")
        os.replace(destination, backup)
    try:
        os.replace(temp_dir, destination)
    except Exception:
        if backup is not None and backup.exists() and not destination.exists():
            os.replace(backup, destination)
        raise
    if backup is not None:
        shutil.rmtree(backup)


def _validate_published_station_set(config: AlertPlusConfig) -> tuple[object, object]:
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)
    if config.station_set != "alert_plus_table_a2":
        raise ValueError("Canonical Alert Plus runs require alert_plus_table_a2")
    if len(station_set.stations) != 40 or len(set(station_set.stations)) != 40:
        raise ValueError("Alert Plus Table A2 must contain 40 unique entries")
    if "MXCO" in station_set.stations:
        raise ValueError("MXCO is not a published Alert Plus Table A2 station")
    if set(station_set.station_n_sigma) != set(station_set.stations):
        raise ValueError("Every Table A2 station must have an explicit n_sigma")
    if any(
        station_set.station_metadata[station].get("n_sigma_source")
        != "souvatzoglou_2014_table_a2"
        for station in station_set.stations
    ):
        raise ValueError("Every Table A2 n_sigma must retain published provenance")
    return station_config, station_set


def _run_canonical(
    table: pd.DataFrame,
    config: AlertPlusConfig,
    station_set: object,
    output_dir: Path,
    event: AlertPlusEvent,
    data_mode: str,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, EventComparisonResult]:
    algorithm = config.algorithm
    states = compute_canonical_station_states(
        table,
        station_n_sigma=station_set.station_n_sigma,
        baseline_minutes=algorithm.baseline_minutes,
        baseline_delay_minutes=algorithm.baseline_delay_minutes,
        baseline_required_points=algorithm.baseline_required_points,
        standard_deviation_ddof=algorithm.standard_deviation_ddof,
        station_alert_consecutive_points=algorithm.station_alert_consecutive_points,
        station_alert_hold_minutes=algorithm.station_alert_hold_minutes,
    )
    network = compute_canonical_network_states(
        states,
        min_stations=algorithm.network_alert_min_stations,
        window_minutes=algorithm.network_alert_window_minutes,
    )
    alerts = general_alert_events(network)
    states.to_parquet(output_dir / "station_states.parquet", index=False)
    network.to_parquet(output_dir / "network_states.parquet", index=False)
    station_alert_intervals(states).to_csv(
        output_dir / "station_alert_intervals.csv", index=False
    )
    alerts.to_csv(output_dir / "network_alerts.csv", index=False)
    audit = audit_n_sigma(
        output_dir / "station_states.parquet",
        config.station_config,
        config.station_set,
        output_dir / "n_sigma_audit.md",
    )
    if not audit.passed:
        raise AssertionError("Canonical n_sigma audit failed")
    comparison = compare_event_to_publication(
        event,
        states,
        network,
        output_dir,
        data_mode=data_mode,
        algorithm_mode="canonical",
    )
    return states, network, alerts, comparison


def _run_legacy(
    table: pd.DataFrame,
    config: AlertPlusConfig,
    station_config: object,
    station_set: object,
    output_dir: Path,
    data_mode: str,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    features = compute_station_features(
        table,
        station_n_sigma=station_set.station_n_sigma,
        default_n_sigma=station_config.default_n_sigma,
        baseline_minutes=config.algorithm.baseline_minutes,
        baseline_delay_minutes=config.algorithm.baseline_delay_minutes,
        extreme_spike_threshold_pct=station_config.extreme_spike_threshold_pct,
        alert_cooldown_minutes=station_config.alert_cooldown_minutes,
        consecutive_exceedances_required=config.algorithm.station_alert_consecutive_points,
        qc_filtering=True,
    )
    summary, times = build_station_alert_summaries(features)
    alerts = compute_network_alerts(
        summary,
        times,
        window_minutes=config.algorithm.network_alert_window_minutes,
        min_stations=config.algorithm.network_alert_min_stations,
    )
    features.to_parquet(output_dir / "station_features_legacy.parquet", index=False)
    summary.to_csv(output_dir / "station_summary_legacy.csv", index=False)
    times.to_csv(output_dir / "station_alert_times_legacy.csv", index=False)
    alerts.to_csv(output_dir / "network_alerts.csv", index=False)
    (output_dir / "legacy_qc_summary.md").write_text(
        "\n".join(
            [
                "# Alert Plus Legacy-QC Sensitivity Result",
                "",
                f"- Data mode: `{data_mode}`",
                "- Algorithm mode: `legacy_qc`",
                "- Scientific interpretation: not canonical",
                f"- General Alerts: {len(alerts)}",
                "",
                "This branch retains the earlier spike filtering, quality classification and station cooldown solely for regression comparison.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return features, alerts


def run_alert_plus_event(
    config_path: str | Path,
    event_id: str,
    *,
    data_mode: str = "offline_revori",
    algorithm_mode: str = "canonical",
    output_root: str | Path = "reports/alert_plus",
    overwrite: bool = False,
    force_download: bool = False,
    input_path: str | Path | None = None,
) -> AlertPlusRunResult:
    started_at = datetime.now(timezone.utc)
    config = load_alert_plus_config(config_path)
    if algorithm_mode not in ALGORITHM_MODES:
        raise ValueError(f"Unknown algorithm_mode: {algorithm_mode}")
    if data_mode == "arrival_replay":
        raise ValueError("Use alert-plus-replay for arrival_replay input")
    events = load_alert_plus_events(config.event_catalog)
    normalized_event_id = event_id.upper()
    if normalized_event_id not in events:
        raise KeyError(f"Unknown Alert Plus event: {event_id}")
    event = events[normalized_event_id]
    station_config, station_set = _validate_published_station_set(config)
    run_id = (
        f"{config.spec_id}_{normalized_event_id.lower()}_{data_mode}_"
        f"{algorithm_mode}_{config.config_sha256[:8]}"
    )
    destination = (
        Path(output_root)
        / normalized_event_id.lower()
        / data_mode
        / algorithm_mode
        / run_id
    )
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp_dir = destination.parent / f".{run_id}.tmp-{uuid.uuid4().hex}"
    temp_dir.mkdir(parents=True)
    try:
        if input_path is None:
            ingest_config = _build_ingest_config(
                config, event, station_set.stations, data_mode, temp_dir
            )
            table_path, retrieval_manifest, table = download_event(
                ingest_config,
                force=force_download,
                tolerate_station_failures=True,
            )
        else:
            table_path = Path(input_path)
            if not table_path.exists():
                raise FileNotFoundError(f"Normalized input does not exist: {table_path}")
            table = pd.read_parquet(table_path)
            candidates = [
                table_path.parent / "retrieval_manifest.json",
                table_path.parent.parent / "retrieval_manifest.json",
            ]
            retrieval_manifest = next(
                (candidate for candidate in candidates if candidate.exists()), None
            )
            if retrieval_manifest is None:
                raise FileNotFoundError(
                    "Cached input must be accompanied by retrieval_manifest.json"
                )
        input_path = temp_dir / "nm_counts_1min.parquet"
        shutil.copy2(table_path, input_path)
        shutil.copy2(retrieval_manifest, temp_dir / "retrieval_manifest.json")
        comparison: EventComparisonResult | None = None
        if algorithm_mode == "canonical":
            _, _, alerts, comparison = _run_canonical(
                table, config, station_set, temp_dir, event, data_mode
            )
            general_time = (
                ""
                if alerts.empty
                else pd.Timestamp(alerts.iloc[0]["general_alert_time"]).isoformat()
            )
            scientific_acceptance = (
                "pass" if comparison.scientific_passed else "fail"
            )
        else:
            _, alerts = _run_legacy(
                table, config, station_config, station_set, temp_dir, data_mode
            )
            general_time = (
                "" if alerts.empty else str(alerts.iloc[0]["general_alert_time"])
            )
            scientific_acceptance = "not_applicable_legacy_qc"
        _validate_relative_markdown_links(temp_dir)
        retrieval_records = json.loads(
            (temp_dir / "retrieval_manifest.json").read_text(encoding="utf-8")
        )
        raw_records = [
            {
                "url": record["url"],
                "raw_file": record["raw_file"],
                "raw_sha256": record["raw_sha256"],
                "source_table": record["tabchoice"],
                "source_dtype": record["dtype"],
                "status": record["status"],
            }
            for record in retrieval_records
        ]
        output_hashes = {
            str(path.relative_to(temp_dir)): _sha256_file(path)
            for path in sorted(temp_dir.rglob("*"))
            if path.is_file() and path.name != "run_manifest.json"
        }
        manifest = {
            "run_id": run_id,
            "status": "complete",
            "started_at_utc": started_at.isoformat(),
            "completed_at_utc": datetime.now(timezone.utc).isoformat(),
            "event_id": normalized_event_id,
            "data_mode": data_mode,
            "algorithm_mode": algorithm_mode,
            "configuration": _jsonable_config(config),
            "event": {
                **asdict(event),
                "start_utc": event.start_utc.isoformat(),
                "end_utc": event.end_utc.isoformat(),
                "evaluation_start_utc": event.evaluation_start_utc.isoformat(),
                "evaluation_end_utc": event.evaluation_end_utc.isoformat(),
                "published_general_alert_utc": (
                    event.published_general_alert_utc.isoformat()
                    if event.published_general_alert_utc
                    else None
                ),
                "official_onset_utc": (
                    event.official_onset_utc.isoformat()
                    if event.official_onset_utc
                    else None
                ),
                "truth_source_retrieved_utc": (
                    event.truth_source_retrieved_utc.isoformat()
                    if event.truth_source_retrieved_utc
                    else None
                ),
                "expected_station_alerts": {
                    station: timestamp.isoformat()
                    for station, timestamp in event.expected_station_alerts.items()
                },
            },
            "input_sha256": _sha256_file(input_path),
            "source_sha256": _source_sha256(),
            "raw_inputs": raw_records,
            "output_sha256": output_hashes,
            "general_alert_time": general_time or None,
            "implementation_acceptance": (
                comparison.implementation_passed if comparison else None
            ),
            "scientific_acceptance": scientific_acceptance,
            "real_time_replay_status": "blocked_by_arrival_data",
        }
        (temp_dir / "run_manifest.json").write_text(
            json.dumps(manifest, indent=2, default=str) + "\n", encoding="utf-8"
        )
        _atomic_publish(temp_dir, destination, overwrite)
    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise
    return AlertPlusRunResult(
        output_dir=destination,
        run_manifest=destination / "run_manifest.json",
        event_id=normalized_event_id,
        data_mode=data_mode,
        algorithm_mode=algorithm_mode,
        general_alert_time=general_time,
        scientific_acceptance=scientific_acceptance,
    )
