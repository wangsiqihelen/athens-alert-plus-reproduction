from __future__ import annotations

import json
import hashlib
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from .alert_plus_config import AlertPlusEvent


@dataclass(frozen=True)
class EventComparisonResult:
    comparison_csv: Path
    diagnostics_csv: Path
    report_path: Path
    actual_general_alert_utc: pd.Timestamp | None
    implementation_passed: bool
    scientific_passed: bool
    general_alert_time_error_minutes: float | None
    matched_key_station_count: int


def compare_data_mode_runs(
    first_run_dir: str | Path,
    second_run_dir: str | Path,
    output_dir: str | Path,
) -> tuple[Path, Path]:
    first_path = Path(first_run_dir)
    second_path = Path(second_run_dir)
    first_manifest = json.loads(
        (first_path / "run_manifest.json").read_text(encoding="utf-8")
    )
    second_manifest = json.loads(
        (second_path / "run_manifest.json").read_text(encoding="utf-8")
    )
    first = pd.read_csv(first_path / "publication_comparison.csv").rename(
        columns={
            "actual_time_utc": "first_actual_time_utc",
            "time_error_minutes": "first_time_error_minutes",
            "detected": "first_detected",
            "maximum_consecutive_exceedances": "first_maximum_consecutive_exceedances",
        }
    )
    second = pd.read_csv(second_path / "publication_comparison.csv").rename(
        columns={
            "actual_time_utc": "second_actual_time_utc",
            "time_error_minutes": "second_time_error_minutes",
            "detected": "second_detected",
            "maximum_consecutive_exceedances": "second_maximum_consecutive_exceedances",
        }
    )
    joined = first.merge(
        second.drop(columns=["expected_time_utc"]),
        on=["record_type", "identifier"],
        validate="one_to_one",
    )
    joined.insert(2, "first_data_mode", first_manifest["data_mode"])
    joined.insert(3, "second_data_mode", second_manifest["data_mode"])
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    csv_path = destination / "data_mode_comparison.csv"
    joined.to_csv(csv_path, index=False)
    report_path = destination / "data_mode_comparison.md"
    lines = [
        "# Alert Plus Data-Mode Comparison",
        "",
        f"- First: `{first_manifest['data_mode']}`",
        f"- Second: `{second_manifest['data_mode']}`",
        "",
        "| Identifier | First time | Second time | First max run | Second max run |",
        "|---|---|---|---:|---:|",
    ]
    for row in joined.itertuples(index=False):
        lines.append(
            f"| {row.identifier} | {row.first_actual_time_utc if pd.notna(row.first_actual_time_utc) else 'None'} | "
            f"{row.second_actual_time_utc if pd.notna(row.second_actual_time_utc) else 'None'} | "
            f"{row.first_maximum_consecutive_exceedances if pd.notna(row.first_maximum_consecutive_exceedances) else 'N/A'} | "
            f"{row.second_maximum_consecutive_exceedances if pd.notna(row.second_maximum_consecutive_exceedances) else 'N/A'} |"
        )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return csv_path, report_path


def compare_saved_event_run(
    config_path: str | Path,
    event_id: str,
    run_dir: str | Path,
    *,
    overwrite: bool = False,
) -> EventComparisonResult:
    from .alert_plus_config import load_alert_plus_config, load_alert_plus_events

    destination = Path(run_dir)
    expected_outputs = [
        destination / "publication_comparison.csv",
        destination / "threshold_diagnostics.csv",
        destination / "publication_comparison.md",
        destination / "near_miss_stations.csv",
        destination / "near_miss_diagnostics.md",
    ]
    if not overwrite and any(path.exists() for path in expected_outputs):
        raise FileExistsError("Comparison output exists; pass --overwrite to replace it")
    config = load_alert_plus_config(config_path)
    events = load_alert_plus_events(config.event_catalog)
    event = events[event_id.upper()]
    manifest_path = destination / "run_manifest.json"
    manifest = (
        json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest_path.exists()
        else {}
    )
    result = compare_event_to_publication(
        event,
        pd.read_parquet(destination / "station_states.parquet"),
        pd.read_parquet(destination / "network_states.parquet"),
        destination,
        data_mode=str(manifest.get("data_mode", "unspecified")),
        algorithm_mode=str(manifest.get("algorithm_mode", "canonical")),
    )
    if manifest:
        output_hashes = manifest.setdefault("output_sha256", {})
        for path in expected_outputs:
            output_hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest_path.write_text(
            json.dumps(manifest, indent=2, default=str) + "\n", encoding="utf-8"
        )
    return result


def _time_text(value: object) -> str:
    return "" if value is None or pd.isna(value) else pd.Timestamp(value).isoformat()


def _minutes(actual: object, expected: object) -> float | None:
    if actual is None or expected is None or pd.isna(actual) or pd.isna(expected):
        return None
    return float(
        (pd.Timestamp(actual) - pd.Timestamp(expected)) / pd.Timedelta(minutes=1)
    )


def compare_event_to_publication(
    event: AlertPlusEvent,
    station_states: pd.DataFrame,
    network_states: pd.DataFrame,
    output_dir: str | Path,
    *,
    data_mode: str = "unspecified",
    algorithm_mode: str = "canonical",
) -> EventComparisonResult:
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    station_data = station_states.copy()
    station_data["timestamp_utc"] = pd.to_datetime(
        station_data["timestamp_utc"], utc=True
    )
    network_data = network_states.copy()
    network_data["timestamp_utc"] = pd.to_datetime(
        network_data["timestamp_utc"], utc=True
    )
    station_window = station_data[
        station_data["timestamp_utc"].between(
            event.evaluation_start_utc,
            event.evaluation_end_utc,
            inclusive="both",
        )
    ]
    network_window = network_data[
        network_data["timestamp_utc"].between(
            event.evaluation_start_utc,
            event.evaluation_end_utc,
            inclusive="both",
        )
    ]
    general_starts = network_window[network_window["general_alert_started"]]
    actual_general = (
        pd.Timestamp(general_starts.iloc[0]["timestamp_utc"])
        if not general_starts.empty
        else None
    )
    actual_triggering: list[str] = []
    if not general_starts.empty:
        actual_triggering = json.loads(general_starts.iloc[0]["triggering_stations"])

    records: list[dict[str, object]] = []
    diagnostics: list[pd.DataFrame] = []
    for station, expected in event.expected_station_alerts.items():
        rows = station_window[station_window["station"].eq(station)]
        starts = rows[rows["station_alert_started"]]
        actual = (
            pd.Timestamp(starts.iloc[0]["timestamp_utc"])
            if not starts.empty
            else None
        )
        records.append(
            {
                "record_type": "station",
                "identifier": station,
                "expected_time_utc": _time_text(expected),
                "actual_time_utc": _time_text(actual),
                "time_error_minutes": _minutes(actual, expected),
                "detected": actual is not None,
                "maximum_consecutive_exceedances": int(
                    rows["consecutive_exceedances"].max()
                )
                if not rows.empty
                else 0,
            }
        )
        diagnostic = rows[
            rows["timestamp_utc"].between(
                expected - pd.Timedelta(minutes=3),
                expected + pd.Timedelta(minutes=3),
                inclusive="both",
            )
        ].copy()
        if not diagnostic.empty:
            diagnostic.insert(0, "expected_alert_time_utc", expected)
            diagnostics.append(
                diagnostic.loc[
                    :,
                    [
                        "expected_alert_time_utc",
                        "station",
                        "timestamp_utc",
                        "value",
                        "baseline_valid_points",
                        "baseline_mean",
                        "baseline_std",
                        "n_sigma",
                        "threshold",
                        "excess",
                        "exceeds_threshold",
                        "consecutive_exceedances",
                        "station_level",
                    ],
                ]
            )
    reference_time = event.published_general_alert_utc or event.official_onset_utc
    general_error = _minutes(actual_general, reference_time)
    records.append(
        {
            "record_type": "network",
            "identifier": "GENERAL_ALERT",
            "expected_time_utc": _time_text(reference_time),
            "actual_time_utc": _time_text(actual_general),
            "time_error_minutes": general_error,
            "detected": actual_general is not None,
            "maximum_consecutive_exceedances": pd.NA,
        }
    )
    comparison = pd.DataFrame.from_records(records)
    comparison_csv = destination / "publication_comparison.csv"
    diagnostics_csv = destination / "threshold_diagnostics.csv"
    comparison.to_csv(comparison_csv, index=False)
    if diagnostics:
        pd.concat(diagnostics, ignore_index=True).to_csv(diagnostics_csv, index=False)
    else:
        pd.DataFrame(
            columns=[
                "expected_alert_time_utc",
                "station",
                "timestamp_utc",
                "value",
                "baseline_valid_points",
                "baseline_mean",
                "baseline_std",
                "n_sigma",
                "threshold",
                "excess",
                "exceeds_threshold",
                "consecutive_exceedances",
                "station_level",
            ]
        ).to_csv(diagnostics_csv, index=False)

    near_miss_csv = destination / "near_miss_stations.csv"
    near_miss_report = destination / "near_miss_diagnostics.md"
    station_summary = (
        station_window.groupby("station", observed=True)
        .agg(
            maximum_consecutive_exceedances=("consecutive_exceedances", "max"),
            valid_minutes=("canonical_value_valid", "sum"),
            station_alert_starts=("station_alert_started", "sum"),
        )
        .reset_index()
    )
    all_stations = sorted(station_data["station"].astype(str).unique())
    summarized = set(station_summary["station"].astype(str))
    missing_rows = pd.DataFrame(
        {
            "station": [station for station in all_stations if station not in summarized],
            "maximum_consecutive_exceedances": 0,
            "valid_minutes": 0,
            "station_alert_starts": 0,
        }
    )
    station_summary = pd.concat([station_summary, missing_rows], ignore_index=True)
    station_summary["unavailable"] = station_summary["valid_minutes"].eq(0)
    station_summary.sort_values(
        ["maximum_consecutive_exceedances", "valid_minutes", "station"],
        ascending=[False, False, True],
    ).to_csv(near_miss_csv, index=False)
    valid_thresholds = station_window[
        station_window["canonical_value_valid"]
        & station_window["threshold"].notna()
        & ~station_window["exceeds_threshold"]
    ].copy()
    valid_thresholds["threshold_shortfall"] = (
        valid_thresholds["threshold"] - valid_thresholds["value"]
    )
    closest = valid_thresholds.nsmallest(10, "threshold_shortfall")
    network_count_column = (
        "eligible_station_alert_count"
        if "eligible_station_alert_count" in network_window
        else "active_alert_station_count"
    )
    max_active = (
        int(network_window[network_count_column].max())
        if not network_window.empty
        else 0
    )
    unavailable = station_summary.loc[station_summary["unavailable"], "station"].tolist()
    near_lines = [
        f"# {event.event_id} Near-Miss Diagnostics",
        "",
        f"- Outcome: {'TP' if actual_general is not None else 'FN'}",
        f"- Maximum Station Alerts in the 15-minute network window: {max_active}",
        f"- Unavailable stations: {', '.join(unavailable) or 'None'}",
        "",
        "## Closest non-exceeding station minutes",
        "",
        "| Station | Time | Value | Threshold | Shortfall | Consecutive |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for row in closest.itertuples(index=False):
        near_lines.append(
            f"| {row.station} | {pd.Timestamp(row.timestamp_utc).isoformat()} | "
            f"{row.value} | {row.threshold} | {row.threshold_shortfall} | "
            f"{row.consecutive_exceedances} |"
        )
    near_lines.extend(["", "- [Station summary](near_miss_stations.csv)"])
    near_miss_report.write_text("\n".join(near_lines) + "\n", encoding="utf-8")

    matched_key_stations = len(
        set(actual_triggering).intersection(event.scientific_key_stations)
    )
    if event.expected_detection:
        if event.published_general_alert_utc is None and event.official_onset_utc:
            time_pass = actual_general is not None
        else:
            time_pass = (
                general_error is not None
                and abs(general_error) <= event.scientific_time_tolerance_minutes
            )
        station_pass = (
            matched_key_stations >= event.scientific_min_key_stations
            if event.scientific_min_key_stations > 0
            else True
        )
        scientific_passed = bool(time_pass and station_pass)
    else:
        scientific_passed = actual_general is None
    report_path = destination / "publication_comparison.md"
    lines = [
        f"# {event.event_id} Alert Plus Publication Comparison",
        "",
        "## Outcome",
        "",
        f"- Data mode: `{data_mode}`",
        f"- Algorithm mode: `{algorithm_mode}`",
        "- Implementation comparison generated: yes",
        f"- Expected detection: {'yes' if event.expected_detection else 'no'}",
        f"- Published General Alert: {_time_text(event.published_general_alert_utc) or 'None'}",
        f"- Official GLE onset: {_time_text(event.official_onset_utc) or 'None'}",
        f"- Replicated General Alert: {_time_text(actual_general) or 'None'}",
        f"- General Alert error: {general_error if general_error is not None else 'N/A'} minutes",
        f"- Triggering stations: {', '.join(actual_triggering) if actual_triggering else 'None'}",
        f"- Matched scientific key stations: {matched_key_stations}",
        f"- Scientific acceptance: {'PASS' if scientific_passed else 'FAIL'}",
        "",
        "## Station Comparison",
        "",
        "| Station | Published | Replicated | Error (min) | Max consecutive |",
        "|---|---|---|---:|---:|",
    ]
    for row in comparison[comparison["record_type"].eq("station")].itertuples(
        index=False
    ):
        lines.append(
            f"| {row.identifier} | {row.expected_time_utc} | "
            f"{row.actual_time_utc or 'None'} | "
            f"{row.time_error_minutes if pd.notna(row.time_error_minutes) else 'N/A'} | "
            f"{row.maximum_consecutive_exceedances} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "This is an offline NMDB comparison. Failure does not justify changing published Table A2 thresholds; inspect the threshold diagnostics, ori/revori differences, and unavailable arrival/server timestamps.",
            "",
            "- [Comparison CSV](publication_comparison.csv)",
            "- [Threshold diagnostics](threshold_diagnostics.csv)",
            "- [Near-miss diagnostics](near_miss_diagnostics.md)",
        ]
    )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return EventComparisonResult(
        comparison_csv=comparison_csv,
        diagnostics_csv=diagnostics_csv,
        report_path=report_path,
        actual_general_alert_utc=actual_general,
        implementation_passed=True,
        scientific_passed=scientific_passed,
        general_alert_time_error_minutes=general_error,
        matched_key_station_count=matched_key_stations,
    )
