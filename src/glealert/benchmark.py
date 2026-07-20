from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from .alert_plus_config import load_alert_plus_config, load_alert_plus_events
from .alert_plus_config import table_for_data_mode
from .alert_plus_pipeline import (
    _atomic_publish,
    _sha256_file,
    _source_sha256,
    run_alert_plus_event,
)
from .canonical import (
    CanonicalNetworkRuntime,
    CanonicalStationRuntime,
    compute_canonical_network_states_with_runtime,
    compute_canonical_station_states_with_runtime,
    general_alert_events,
)
from .station_alerts import load_station_alert_config, resolve_station_set
from .config import DataConfig, EventConfig, RunConfig
from .ingest import download_event


EVENT_BENCHMARK_COLUMNS = [
    "event_id",
    "validation_group",
    "official_onset_utc",
    "match_window_start_utc",
    "match_window_end_utc",
    "first_network_alert_utc",
    "outcome",
    "alert_offset_minutes",
    "available_station_count",
    "station_minute_coverage",
    "triggering_stations",
    "data_mode",
    "algorithm_mode",
    "status",
    "failure_classification",
]


@dataclass(frozen=True)
class BenchmarkResult:
    summary_csv: Path
    report_path: Path


def _stable_parquet_schema(frame: pd.DataFrame) -> pa.Schema:
    """Use a fixed timestamp unit so chunk content cannot change the schema."""
    inferred = pa.Table.from_pandas(frame, preserve_index=False).schema
    fields = [
        pa.field(
            field.name,
            pa.timestamp("us", tz=field.type.tz),
            nullable=field.nullable,
            metadata=field.metadata,
        )
        if pa.types.is_timestamp(field.type)
        else field
        for field in inferred
    ]
    return pa.schema(fields, metadata=inferred.metadata)


def clean_verified_raw_responses(
    manifest_paths: list[str | Path], *, delete: bool = False
) -> dict[str, object]:
    """Verify normalized outputs and raw hashes, then optionally delete raw files."""
    verified: set[Path] = set()
    for raw_manifest in manifest_paths:
        manifest_path = Path(raw_manifest)
        normalized = manifest_path.parent / "nm_counts_1min.parquet"
        if not normalized.exists():
            raise FileNotFoundError(f"Normalized table missing beside {manifest_path}")
        records = json.loads(manifest_path.read_text(encoding="utf-8"))
        for record in records:
            if record.get("status") != "ok" or not record.get("raw_file"):
                continue
            raw_path = Path(str(record["raw_file"]))
            if not raw_path.exists():
                raise FileNotFoundError(f"Raw response missing: {raw_path}")
            if _sha256_file(raw_path) != record.get("raw_sha256"):
                raise ValueError(f"Raw response hash mismatch: {raw_path}")
            verified.add(raw_path)
    total_bytes = sum(path.stat().st_size for path in verified)
    if delete:
        for path in verified:
            path.unlink()
    return {
        "verified_files": len(verified),
        "verified_bytes": total_bytes,
        "deleted": delete,
    }


def classify_alert_times(
    alert_times: list[pd.Timestamp], truth_events: dict[str, object]
) -> pd.DataFrame:
    """Classify chronological General Alert starts against inclusive truth windows."""
    detected: set[str] = set()
    records: list[dict[str, str]] = []
    for raw_time in sorted(pd.Timestamp(value) for value in alert_times):
        event_time = raw_time.tz_localize("UTC") if raw_time.tzinfo is None else raw_time.tz_convert("UTC")
        matching = [
            event
            for event in truth_events.values()
            if event.evaluation_start_utc <= event_time <= event.evaluation_end_utc
        ]
        matching_ids = [event.event_id for event in matching]
        new_expected = [
            event.event_id
            for event in matching
            if event.expected_detection and event.event_id not in detected
        ]
        if new_expected:
            classification = "true_positive"
            detected.update(new_expected)
        elif matching_ids:
            classification = "gle_window_extra"
        else:
            classification = "false_alert"
        records.append(
            {
                "general_alert_time": event_time.isoformat(),
                "classification": classification,
                "truth_event_id": ",".join(matching_ids),
            }
        )
    return pd.DataFrame.from_records(
        records,
        columns=["general_alert_time", "classification", "truth_event_id"],
    )


def assign_operational_fp_episodes(
    events: pd.DataFrame, *, episode_gap_hours: int = 6
) -> tuple[pd.DataFrame, int]:
    if episode_gap_hours <= 0:
        raise ValueError("episode_gap_hours must be positive")
    result = events.copy()
    result["operational_episode_id"] = ""
    false_rows = result[result["classification"].eq("false_alert")].copy()
    false_rows["_time"] = pd.to_datetime(false_rows["general_alert_time"], utc=True)
    episode_count = 0
    previous: pd.Timestamp | None = None
    for index in false_rows.sort_values("_time").index:
        event_time = pd.Timestamp(false_rows.at[index, "_time"])
        if previous is None or event_time - previous > pd.Timedelta(hours=episode_gap_hours):
            episode_count += 1
        result.at[index, "operational_episode_id"] = f"FP-{episode_count:04d}"
        previous = event_time
    return result, episode_count


def _event_coverage(run_dir: Path, event: object, configured_stations: int) -> tuple[int, float]:
    states = pd.read_parquet(
        run_dir / "station_states.parquet",
        columns=["station", "timestamp_utc", "canonical_value_valid"],
    )
    states["timestamp_utc"] = pd.to_datetime(states["timestamp_utc"], utc=True)
    window = states[
        states["timestamp_utc"].between(
            event.evaluation_start_utc,
            event.evaluation_end_utc,
            inclusive="both",
        )
    ]
    valid = window[window["canonical_value_valid"].fillna(False)]
    available = int(valid["station"].nunique())
    expected_minutes = int(
        (pd.Timestamp(event.evaluation_end_utc) - pd.Timestamp(event.evaluation_start_utc))
        / pd.Timedelta(minutes=1)
    ) + 1
    denominator = configured_stations * expected_minutes
    coverage = float(len(valid) / denominator) if denominator else 0.0
    return available, coverage


def download_continuous_monthly_chunks(
    config_path: str | Path,
    *,
    data_mode: str,
    download_root: str | Path,
    start_utc: str = "2000-01-01T00:00:00Z",
    end_utc_exclusive: str = "2013-01-01T00:00:00Z",
    force_download: bool = False,
) -> list[Path]:
    """Download month-sized one-minute grids with 65-minute input overlap."""
    config = load_alert_plus_config(config_path)
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)
    start = pd.Timestamp(start_utc)
    end = pd.Timestamp(end_utc_exclusive)
    if start.tzinfo is None or end.tzinfo is None or start >= end:
        raise ValueError("Continuous benchmark bounds must be ordered UTC timestamps")
    start = start.tz_convert("UTC")
    end = end.tz_convert("UTC")
    cursor = start
    paths: list[Path] = []
    processed_root = Path(download_root) / data_mode
    while cursor < end:
        next_month = min(cursor + pd.offsets.MonthBegin(1), end)
        input_start = cursor - pd.Timedelta(minutes=65)
        run_id = f"{cursor:%Y_%m}"
        ingest = RunConfig(
            run_id=run_id,
            event=EventConfig(
                name=f"CONTINUOUS_{cursor:%Y_%m}",
                start_utc=input_start.to_pydatetime(),
                end_utc=next_month.to_pydatetime(),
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
            stations=station_set.stations,
        )
        table_path, _, _ = download_event(
            ingest,
            force=force_download,
            tolerate_station_failures=True,
        )
        paths.append(table_path)
        cursor = next_month
    return paths


def run_event_benchmark(
    config_path: str | Path,
    *,
    data_mode: str,
    output_root: str | Path,
    overwrite: bool = False,
    force_download: bool = False,
    event_ids: tuple[str, ...] | None = None,
    validation_group: str = "post_publication_validation",
    analysis_start_utc: str | None = None,
    analysis_end_utc_exclusive: str | None = None,
) -> BenchmarkResult:
    started_at = datetime.now(timezone.utc)
    config = load_alert_plus_config(config_path)
    events = load_alert_plus_events(config.event_catalog)
    selected = event_ids or tuple(
        event_id
        for event_id, event in events.items()
        if event.validation_group == validation_group
    )
    analysis_start = pd.Timestamp(analysis_start_utc) if analysis_start_utc else None
    analysis_end = (
        pd.Timestamp(analysis_end_utc_exclusive)
        if analysis_end_utc_exclusive
        else None
    )
    selected = tuple(
        event_id
        for event_id in selected
        if (analysis_start is None or pd.Timestamp(events[event_id].evaluation_end_utc) >= analysis_start)
        and (analysis_end is None or pd.Timestamp(events[event_id].evaluation_start_utc) < analysis_end)
    )
    if not selected:
        raise ValueError("No events match the requested validation group and interval")
    final_benchmark_dir = (
        Path(output_root)
        / "benchmarks"
        / validation_group
        / data_mode
        / "canonical"
    )
    if final_benchmark_dir.exists() and not overwrite:
        raise FileExistsError(
            f"Event benchmark output exists: {final_benchmark_dir}; pass --overwrite"
        )
    final_benchmark_dir.parent.mkdir(parents=True, exist_ok=True)
    benchmark_dir = final_benchmark_dir.parent / (
        f".{data_mode}.tmp-{uuid.uuid4().hex}"
    )
    benchmark_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, object]] = []
    run_manifests: list[Path] = []
    for event_id in selected:
        event = events[event_id]
        try:
            result = run_alert_plus_event(
                config_path,
                event_id,
                data_mode=data_mode,
                algorithm_mode="canonical",
                output_root=output_root,
                overwrite=overwrite,
                force_download=force_download,
            )
            comparison = pd.read_csv(result.output_dir / "publication_comparison.csv")
            run_manifests.append(result.run_manifest)
            network = comparison[comparison["identifier"].eq("GENERAL_ALERT")].iloc[0]
            alerts = pd.read_csv(result.output_dir / "network_alerts.csv")
            triggering = "[]"
            actual_text = network["actual_time_utc"]
            if pd.notna(actual_text) and not alerts.empty:
                alert_times = pd.to_datetime(alerts["general_alert_time"], utc=True)
                matching_alert = alerts[alert_times.eq(pd.Timestamp(actual_text))]
                if not matching_alert.empty:
                    triggering = matching_alert.iloc[0]["triggering_stations"]
            available, coverage = _event_coverage(
                result.output_dir, event, len(config.station_config_payload["station_sets"][config.station_set]["stations"])
            )
            actual = pd.Timestamp(actual_text) if pd.notna(actual_text) else None
            reference = event.official_onset_utc or event.published_general_alert_utc
            offset = (
                float((actual - pd.Timestamp(reference)) / pd.Timedelta(minutes=1))
                if actual is not None and reference is not None
                else pd.NA
            )
            outcome = (
                "TP" if actual is not None else "FN"
            ) if event.expected_detection else "EXPECTED_MISS"
            records.append(
                {
                    "event_id": event_id,
                    "validation_group": event.validation_group,
                    "official_onset_utc": event.official_onset_utc.isoformat() if event.official_onset_utc else "",
                    "match_window_start_utc": event.evaluation_start_utc.isoformat(),
                    "match_window_end_utc": event.evaluation_end_utc.isoformat(),
                    "first_network_alert_utc": actual.isoformat() if actual is not None else "",
                    "outcome": outcome,
                    "alert_offset_minutes": offset,
                    "available_station_count": available,
                    "station_minute_coverage": coverage,
                    "triggering_stations": triggering,
                    "data_mode": data_mode,
                    "algorithm_mode": "canonical",
                    "status": "complete",
                    "failure_classification": "none" if outcome in {"TP", "EXPECTED_MISS"} else (
                        "incomplete_station_coverage" if coverage < 1.0 else "algorithm_or_data_difference"
                    ),
                }
            )
        except Exception as error:
            records.append(
                {
                    "event_id": event_id,
                    "validation_group": event.validation_group,
                    "official_onset_utc": event.official_onset_utc.isoformat() if event.official_onset_utc else "",
                    "match_window_start_utc": event.evaluation_start_utc.isoformat(),
                    "match_window_end_utc": event.evaluation_end_utc.isoformat(),
                    "first_network_alert_utc": "",
                    "outcome": "FN" if event.expected_detection else "EXPECTED_MISS",
                    "alert_offset_minutes": pd.NA,
                    "available_station_count": pd.NA,
                    "station_minute_coverage": pd.NA,
                    "triggering_stations": "[]",
                    "data_mode": data_mode,
                    "algorithm_mode": "canonical",
                    "status": "failed",
                    "failure_classification": f"runtime_error: {error}",
                }
            )
    summary = pd.DataFrame.from_records(records, columns=EVENT_BENCHMARK_COLUMNS)
    summary_csv = benchmark_dir / "event_benchmark.csv"
    summary.to_csv(summary_csv, index=False)
    complete = summary[summary["status"].eq("complete")]
    positives = complete[complete["outcome"].isin(["TP", "FN"])]
    tp = int(positives["outcome"].eq("TP").sum())
    fn = int(positives["outcome"].eq("FN").sum())
    recall = float(tp / (tp + fn)) if tp + fn else float("nan")
    offsets = pd.to_numeric(
        positives.loc[positives["outcome"].eq("TP"), "alert_offset_minutes"],
        errors="coerce",
    ).dropna()
    report_path = benchmark_dir / "event_benchmark.md"
    metrics_path = benchmark_dir / "event_metrics.json"
    metrics_path.write_text(
        json.dumps(
            {
                "validation_group": validation_group,
                "tp": tp,
                "fn": fn,
                "recall": recall if pd.notna(recall) else None,
                "false_alert_metrics_available": False,
                "tn_reported": False,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report_path.write_text(
        "\n".join(
            [
                f"# Alert Plus {validation_group.replace('_', ' ').title()}",
                "",
                f"- Data mode: `{data_mode}`",
                f"- Events attempted: {len(summary)}",
                f"- Complete runs: {len(complete)}",
                f"- TP: {tp}",
                f"- FN: {fn}",
                f"- Recall: {recall if pd.notna(recall) else 'N/A'}",
                f"- Mean absolute onset offset: {offsets.abs().mean() if not offsets.empty else 'N/A'} minutes",
                f"- Median onset offset: {offsets.median() if not offsets.empty else 'N/A'} minutes",
                "",
                "This event-window benchmark estimates TP/FN only. False alerts require a continuous quiet-time scan; TN is intentionally not reported.",
                "",
                "- [Event table](event_benchmark.csv)",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    output_hashes = {
        path.name: _sha256_file(path)
        for path in [summary_csv, report_path, metrics_path]
    }
    (benchmark_dir / "run_manifest.json").write_text(
        json.dumps(
            {
                "status": "complete",
                "benchmark": validation_group,
                "data_mode": data_mode,
                "algorithm_mode": "canonical",
                "started_at_utc": started_at.isoformat(),
                "completed_at_utc": datetime.now(timezone.utc).isoformat(),
                "config_sha256": config.config_sha256,
                "event_catalog_sha256": _sha256_file(config.event_catalog),
                "source_sha256": _source_sha256(),
                "event_run_manifests": [
                    {
                        "path": str(path),
                        "sha256": _sha256_file(path),
                    }
                    for path in run_manifests
                ],
                "output_sha256": output_hashes,
                "real_time_replay_status": "blocked_by_arrival_data",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _atomic_publish(benchmark_dir, final_benchmark_dir, overwrite)
    return BenchmarkResult(
        final_benchmark_dir / summary_csv.name,
        final_benchmark_dir / report_path.name,
    )


def run_continuous_benchmark_from_chunks(
    config_path: str | Path,
    input_paths: list[str | Path],
    output_dir: str | Path,
    *,
    analysis_start_utc: str | None = None,
    analysis_end_utc_exclusive: str | None = None,
    overwrite: bool = False,
    store_station_states: str = "alerts",
    episode_gap_hours: int = 6,
) -> BenchmarkResult:
    """Run canonical continuous detection over chronological Parquet chunks.

    Chunks may include input overlap. Already emitted timestamps are discarded while
    station and network state are carried across boundaries.
    """
    started_at = datetime.now(timezone.utc)
    if store_station_states not in {"alerts", "all"}:
        raise ValueError("store_station_states must be alerts or all")
    if episode_gap_hours <= 0:
        raise ValueError("episode_gap_hours must be positive")
    config = load_alert_plus_config(config_path)
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)
    station_runtime: dict[str, CanonicalStationRuntime] = {}
    network_runtime = CanonicalNetworkRuntime()
    last_timestamp: pd.Timestamp | None = None
    algorithm = config.algorithm
    truth_events = load_alert_plus_events(config.event_catalog)
    final_destination = Path(output_dir)
    if final_destination.exists() and not overwrite:
        raise FileExistsError(
            f"Continuous benchmark output exists: {final_destination}; pass --overwrite"
        )
    final_destination.parent.mkdir(parents=True, exist_ok=True)
    destination = final_destination.parent / (
        f".{final_destination.name}.tmp-{uuid.uuid4().hex}"
    )
    destination.mkdir(parents=True, exist_ok=True)
    station_writer: pq.ParquetWriter | None = None
    network_writer: pq.ParquetWriter | None = None
    station_schema: pa.Schema | None = None
    network_schema: pa.Schema | None = None
    event_outputs: list[pd.DataFrame] = []
    false_evidence: list[pd.DataFrame] = []
    counts = {"watch": 0, "warning": 0, "alert": 0}
    analysis_minute_count = 0
    processed_chunks = 0
    available_stations: set[str] = set()
    valid_station_minutes = 0
    detected_truth: set[str] = set()
    observed_analysis_start: pd.Timestamp | None = None
    observed_analysis_end: pd.Timestamp | None = None
    analysis_start = pd.Timestamp(analysis_start_utc) if analysis_start_utc else None
    analysis_end = (
        pd.Timestamp(analysis_end_utc_exclusive)
        if analysis_end_utc_exclusive
        else None
    )
    try:
        for raw_path in input_paths:
            chunk = pd.read_parquet(raw_path)
            chunk["timestamp_utc"] = pd.to_datetime(chunk["timestamp_utc"], utc=True)
            if last_timestamp is not None:
                chunk = chunk[chunk["timestamp_utc"] > last_timestamp]
            if chunk.empty:
                continue
            station_states, station_runtime = compute_canonical_station_states_with_runtime(
                chunk,
                station_n_sigma=station_set.station_n_sigma,
                baseline_minutes=algorithm.baseline_minutes,
                baseline_delay_minutes=algorithm.baseline_delay_minutes,
                baseline_required_points=algorithm.baseline_required_points,
                standard_deviation_ddof=algorithm.standard_deviation_ddof,
                station_alert_consecutive_points=algorithm.station_alert_consecutive_points,
                station_alert_hold_minutes=algorithm.station_alert_hold_minutes,
                runtime_states=station_runtime,
            )
            network_states, network_runtime = compute_canonical_network_states_with_runtime(
                station_states,
                min_stations=algorithm.network_alert_min_stations,
                window_minutes=algorithm.network_alert_window_minutes,
                runtime_state=network_runtime,
            )
            station_output = (
                station_states
                if store_station_states == "all"
                else station_states[station_states["station_level"].ne("quiet")]
            )
            if station_schema is None:
                station_schema = _stable_parquet_schema(station_states)
            if network_schema is None:
                network_schema = _stable_parquet_schema(network_states)
            station_table = pa.Table.from_pandas(
                station_output, preserve_index=False, schema=station_schema
            )
            network_table = pa.Table.from_pandas(
                network_states, preserve_index=False, schema=network_schema
            )
            if station_writer is None:
                station_writer = pq.ParquetWriter(
                    destination
                    / (
                        "station_states.parquet"
                        if store_station_states == "all"
                        else "station_alert_evidence.parquet"
                    ),
                    station_table.schema,
                )
                network_writer = pq.ParquetWriter(
                    destination / "network_states.parquet", network_table.schema
                )
            station_writer.write_table(station_table)
            assert network_writer is not None
            network_writer.write_table(network_table)

            analysis_station = station_states
            analysis_network = network_states
            if analysis_start is not None:
                analysis_station = analysis_station[
                    analysis_station["timestamp_utc"] >= analysis_start
                ]
                analysis_network = analysis_network[
                    analysis_network["timestamp_utc"] >= analysis_start
                ]
            if analysis_end is not None:
                analysis_station = analysis_station[
                    analysis_station["timestamp_utc"] < analysis_end
                ]
                analysis_network = analysis_network[
                    analysis_network["timestamp_utc"] < analysis_end
                ]
            if not analysis_network.empty:
                chunk_start = pd.Timestamp(analysis_network["timestamp_utc"].min())
                chunk_end = pd.Timestamp(analysis_network["timestamp_utc"].max())
                observed_analysis_start = (
                    chunk_start
                    if observed_analysis_start is None
                    else min(observed_analysis_start, chunk_start)
                )
                observed_analysis_end = (
                    chunk_end
                    if observed_analysis_end is None
                    else max(observed_analysis_end, chunk_end)
                )
            valid_rows = analysis_station[
                analysis_station["canonical_value_valid"].fillna(False)
            ]
            valid_station_minutes += len(valid_rows)
            available_stations.update(valid_rows["station"].astype(str).unique())
            chunk_counts = analysis_station.groupby("station_level").size().to_dict()
            for level in counts:
                counts[level] += int(chunk_counts.get(level, 0))
            analysis_minute_count += analysis_network["timestamp_utc"].nunique()
            chunk_events = general_alert_events(analysis_network)
            if not chunk_events.empty:
                classifications: list[str] = []
                truth_ids: list[str] = []
                for event_time in pd.to_datetime(
                    chunk_events["general_alert_time"], utc=True
                ):
                    matching_events = [
                        event
                        for event in truth_events.values()
                        if event.evaluation_start_utc
                        <= event_time
                        <= event.evaluation_end_utc
                    ]
                    matching_ids = [event.event_id for event in matching_events]
                    expected_matches = [
                        event.event_id for event in matching_events if event.expected_detection
                    ]
                    new_matches = [
                        event_id for event_id in expected_matches if event_id not in detected_truth
                    ]
                    if new_matches:
                        classification = "true_positive"
                        detected_truth.update(new_matches)
                    elif matching_ids:
                        classification = "gle_window_extra"
                    else:
                        classification = "false_alert"
                    classifications.append(classification)
                    truth_ids.append(",".join(matching_ids))
                chunk_events["classification"] = classifications
                chunk_events["truth_event_id"] = truth_ids
                event_outputs.append(chunk_events)
                for event in chunk_events[
                    chunk_events["classification"].eq("false_alert")
                ].itertuples(index=False):
                    event_time = pd.Timestamp(event.general_alert_time)
                    triggering = json.loads(event.triggering_stations)
                    evidence = station_states[
                        station_states["timestamp_utc"].eq(event_time)
                        & station_states["station"].isin(triggering)
                    ].copy()
                    evidence.insert(0, "general_alert_time", event_time)
                    false_evidence.append(
                        evidence.loc[
                            :,
                            [
                                "general_alert_time",
                                "station",
                                "value",
                                "baseline_mean",
                                "baseline_std",
                                "n_sigma",
                                "threshold",
                                "consecutive_exceedances",
                                "station_alert_start_time",
                            ],
                        ]
                    )
            last_timestamp = pd.Timestamp(chunk["timestamp_utc"].max())
            processed_chunks += 1
    finally:
        if station_writer is not None:
            station_writer.close()
        if network_writer is not None:
            network_writer.close()
    if processed_chunks == 0:
        raise ValueError("No continuous benchmark rows were processed")
    events = (
        pd.concat(event_outputs, ignore_index=True)
        if event_outputs
        else pd.DataFrame(
            columns=[
                "general_alert_time",
                "triggering_stations",
                "triggering_station_start_times",
                "active_alert_station_count",
                "classification",
                "truth_event_id",
            ]
        )
    )
    summary_csv = destination / "general_alerts.csv"
    events.to_csv(summary_csv, index=False)
    evidence_path = destination / "false_alert_evidence.csv"
    if false_evidence:
        pd.concat(false_evidence, ignore_index=True).to_csv(evidence_path, index=False)
    else:
        pd.DataFrame(
            columns=[
                "general_alert_time",
                "station",
                "value",
                "baseline_mean",
                "baseline_std",
                "n_sigma",
                "threshold",
                "consecutive_exceedances",
                "station_alert_start_time",
            ]
        ).to_csv(evidence_path, index=False)
    events, episode_count = assign_operational_fp_episodes(
        events, episode_gap_hours=episode_gap_hours
    )
    events.to_csv(summary_csv, index=False)

    effective_start = analysis_start or observed_analysis_start
    effective_end = analysis_end or (
        observed_analysis_end + pd.Timedelta(minutes=1)
        if observed_analysis_end is not None
        else None
    )
    expected_truth = {
        event.event_id
        for event in truth_events.values()
        if event.expected_detection
        and effective_start is not None
        and effective_end is not None
        and pd.Timestamp(event.evaluation_end_utc) >= effective_start
        and pd.Timestamp(event.evaluation_start_utc) < effective_end
    }
    misses = sorted(expected_truth.difference(detected_truth))
    false_count = int(events["classification"].eq("false_alert").sum())
    tp_count = len(expected_truth.intersection(detected_truth))
    fn_count = len(misses)
    analysis_years = (
        float((effective_end - effective_start) / pd.Timedelta(days=365.2425))
        if effective_start is not None and effective_end is not None
        else 0.0
    )
    fp_per_year = float(episode_count / analysis_years) if analysis_years > 0 else None
    precision = (
        float(tp_count / (tp_count + episode_count))
        if tp_count + episode_count
        else None
    )
    precision_raw = (
        float(tp_count / (tp_count + false_count))
        if tp_count + false_count
        else None
    )
    recall = float(tp_count / (tp_count + fn_count)) if tp_count + fn_count else None
    f1 = (
        float(2 * precision * recall / (precision + recall))
        if precision is not None and recall is not None and precision + recall
        else None
    )
    configured_station_minutes = len(station_set.stations) * analysis_minute_count
    coverage = (
        float(valid_station_minutes / configured_station_minutes)
        if configured_station_minutes
        else 0.0
    )
    metrics_path = destination / "confusion_metrics.json"
    metrics_path.write_text(
        json.dumps(
            {
                "tp": tp_count,
                "fn": fn_count,
                "raw_fp_count": false_count,
                "operational_fp_episode_count": episode_count,
                "episode_gap_hours": episode_gap_hours,
                "recall": recall,
                "precision": precision,
                "precision_raw": precision_raw,
                "f1": f1,
                "fp_per_year": fp_per_year,
                "analysis_years": analysis_years,
                "available_station_count": len(available_stations),
                "station_minute_coverage": coverage,
                "tn_reported": False,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report_path = destination / "continuous_benchmark.md"
    report_path.write_text(
        "\n".join(
            [
                "# Continuous Alert Plus Benchmark",
                "",
                f"- Input chunks: {len(input_paths)}",
                f"- Minutes: {analysis_minute_count}",
                f"- General Alerts: {len(events)}",
                f"- TP: {tp_count}",
                f"- FN: {fn_count}",
                f"- Expected-event misses: {', '.join(misses) or 'None'}",
                f"- Raw false General Alert starts: {false_count}",
                f"- Operational FP episodes ({episode_gap_hours} h): {episode_count}",
                f"- FP episodes/year: {fp_per_year if fp_per_year is not None else 'N/A'}",
                f"- Recall: {recall if recall is not None else 'N/A'}",
                f"- Precision (operational episodes): {precision if precision is not None else 'N/A'}",
                f"- F1 (operational episodes): {f1 if f1 is not None else 'N/A'}",
                f"- Available stations: {len(available_stations)}",
                f"- Station-minute coverage: {coverage}",
                f"- Watch station-minutes: {counts.get('watch', 0)}",
                f"- Warning station-minutes: {counts.get('warning', 0)}",
                f"- Alert station-minutes: {counts.get('alert', 0)}",
                "",
                "Truth windows are the event evaluation windows in the versioned Alert Plus event catalog.",
                "Every false alert retains its triggering station threshold evidence in `false_alert_evidence.csv`.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    output_files = [
        destination
        / (
            "station_states.parquet"
            if store_station_states == "all"
            else "station_alert_evidence.parquet"
        ),
        destination / "network_states.parquet",
        summary_csv,
        evidence_path,
        report_path,
        metrics_path,
    ]
    (destination / "run_manifest.json").write_text(
        json.dumps(
            {
                "status": "complete",
                "benchmark": "continuous",
                "algorithm_mode": "canonical",
                "store_station_states": store_station_states,
                "episode_gap_hours": episode_gap_hours,
                "analysis_start_utc": analysis_start_utc,
                "analysis_end_utc_exclusive": analysis_end_utc_exclusive,
                "started_at_utc": started_at.isoformat(),
                "completed_at_utc": datetime.now(timezone.utc).isoformat(),
                "config_sha256": config.config_sha256,
                "event_catalog_sha256": _sha256_file(config.event_catalog),
                "source_sha256": _source_sha256(),
                "inputs": [
                    {"path": str(path), "sha256": _sha256_file(Path(path))}
                    for path in input_paths
                ],
                "output_sha256": {
                    path.name: _sha256_file(path) for path in output_files
                },
                "real_time_replay_status": "blocked_by_arrival_data",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _atomic_publish(destination, final_destination, overwrite)
    return BenchmarkResult(
        final_destination / summary_csv.name,
        final_destination / report_path.name,
    )


def run_yearly_continuous_benchmark(
    config_path: str | Path,
    *,
    data_mode: str,
    start_year: int,
    end_year_exclusive: int,
    download_root: str | Path,
    output_root: str | Path,
    resume: bool = True,
    overwrite: bool = False,
    force_download: bool = False,
    store_station_states: str = "alerts",
    episode_gap_hours: int = 6,
) -> BenchmarkResult:
    """Run independent warm-started years and keep completed years on failures."""
    if start_year >= end_year_exclusive:
        raise ValueError("start_year must be before end_year_exclusive")
    root = Path(output_root) / "continuous" / data_mode / "canonical"
    root.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, object]] = []
    yearly_event_tables: list[pd.DataFrame] = []
    metrics_records: list[dict[str, object]] = []
    for year in range(start_year, end_year_exclusive):
        year_dir = root / str(year)
        manifest_path = year_dir / "run_manifest.json"
        try:
            reused = False
            if resume and manifest_path.exists():
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                reused = manifest.get("status") == "complete"
            if not reused:
                start = f"{year:04d}-01-01T00:00:00Z"
                end = f"{year + 1:04d}-01-01T00:00:00Z"
                inputs = download_continuous_monthly_chunks(
                    config_path,
                    data_mode=data_mode,
                    download_root=download_root,
                    start_utc=start,
                    end_utc_exclusive=end,
                    force_download=force_download,
                )
                run_continuous_benchmark_from_chunks(
                    config_path,
                    [str(path) for path in inputs],
                    year_dir,
                    analysis_start_utc=start,
                    analysis_end_utc_exclusive=end,
                    overwrite=overwrite,
                    store_station_states=store_station_states,
                    episode_gap_hours=episode_gap_hours,
                )
            events = pd.read_csv(year_dir / "general_alerts.csv")
            metrics = json.loads(
                (year_dir / "confusion_metrics.json").read_text(encoding="utf-8")
            )
            if not events.empty:
                yearly_event_tables.append(events)
            metrics_records.append(metrics)
            records.append(
                {
                    "year": year,
                    "status": "reused" if reused else "complete",
                    "output_dir": str(year_dir),
                    "error": "",
                }
            )
        except Exception as error:
            records.append(
                {
                    "year": year,
                    "status": "failed",
                    "output_dir": str(year_dir),
                    "error": str(error),
                }
            )

    summary = pd.DataFrame.from_records(records)
    summary_csv = root / "yearly_runs.csv"
    summary.to_csv(summary_csv, index=False)
    all_events = (
        pd.concat(yearly_event_tables, ignore_index=True)
        if yearly_event_tables
        else pd.DataFrame(
            columns=["general_alert_time", "classification", "truth_event_id"]
        )
    )
    all_events, operational_fp = assign_operational_fp_episodes(
        all_events, episode_gap_hours=episode_gap_hours
    )
    all_events.to_csv(root / "general_alerts_all_years.csv", index=False)
    tp = int(sum(int(item["tp"]) for item in metrics_records))
    fn = int(sum(int(item["fn"]) for item in metrics_records))
    raw_fp = int(all_events["classification"].eq("false_alert").sum())
    years = float(sum(float(item["analysis_years"]) for item in metrics_records))
    recall = float(tp / (tp + fn)) if tp + fn else None
    precision = float(tp / (tp + operational_fp)) if tp + operational_fp else None
    precision_raw = float(tp / (tp + raw_fp)) if tp + raw_fp else None
    f1 = (
        float(2 * precision * recall / (precision + recall))
        if precision is not None and recall is not None and precision + recall
        else None
    )
    combined_metrics = {
        "tp": tp,
        "fn": fn,
        "raw_fp_count": raw_fp,
        "operational_fp_episode_count": operational_fp,
        "episode_gap_hours": episode_gap_hours,
        "recall": recall,
        "precision": precision,
        "precision_raw": precision_raw,
        "f1": f1,
        "fp_per_year": float(operational_fp / years) if years else None,
        "analysis_years": years,
        "completed_years": int(summary["status"].isin(["complete", "reused"]).sum()),
        "failed_years": int(summary["status"].eq("failed").sum()),
        "tn_reported": False,
    }
    (root / "confusion_metrics.json").write_text(
        json.dumps(combined_metrics, indent=2) + "\n", encoding="utf-8"
    )
    report_path = root / "yearly_benchmark.md"
    report_path.write_text(
        "\n".join(
            [
                "# Yearly Continuous Alert Plus Validation",
                "",
                f"- Data mode: `{data_mode}`",
                f"- Completed/reused years: {combined_metrics['completed_years']}",
                f"- Failed years: {combined_metrics['failed_years']}",
                f"- TP: {tp}",
                f"- FN: {fn}",
                f"- Raw FP starts: {raw_fp}",
                f"- Operational FP episodes: {operational_fp}",
                f"- Recall: {recall if recall is not None else 'N/A'}",
                f"- Precision: {precision if precision is not None else 'N/A'}",
                f"- F1: {f1 if f1 is not None else 'N/A'}",
                "",
                "TN, accuracy and specificity are intentionally not reported.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return BenchmarkResult(summary_csv=summary_csv, report_path=report_path)
