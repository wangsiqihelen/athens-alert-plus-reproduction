from __future__ import annotations

import itertools
import json
from pathlib import Path

import pandas as pd

from .network_alerts import compute_network_alerts
from .reporting import load_ingest_table
from .station_alerts import (
    build_station_alert_summaries,
    compute_station_features,
    load_station_alert_config,
)


SENSITIVITY_COLUMNS = [
    "consecutive_exceedances",
    "network_station_threshold",
    "station_cooldown_minutes",
    "include_degraded_stations",
    "qc_filtering",
    "detects_general_alert",
    "general_alert_time",
    "general_alert_time_changed",
    "network_alert_count",
    "extra_network_alert_count",
    "triggering_stations",
    "usable_station_alerts_in_first_window",
]


def generate_sensitivity_grid(
    *,
    consecutive_exceedances: tuple[int, ...] = (2, 3, 4),
    network_station_thresholds: tuple[int, ...] = (2, 3, 4),
    station_cooldowns: tuple[int, ...] = (60, 180, 360),
    include_degraded: tuple[bool, ...] = (False, True),
    qc_filtering: tuple[bool, ...] = (True, False),
) -> list[dict[str, object]]:
    return [
        {
            "consecutive_exceedances": consecutive,
            "network_station_threshold": network_threshold,
            "station_cooldown_minutes": cooldown,
            "include_degraded_stations": include_quality,
            "qc_filtering": qc_enabled,
        }
        for consecutive, network_threshold, cooldown, include_quality, qc_enabled in itertools.product(
            consecutive_exceedances,
            network_station_thresholds,
            station_cooldowns,
            include_degraded,
            qc_filtering,
        )
    ]


def run_sensitivity(
    input_path: str | Path,
    station_config_path: str | Path,
    output_dir: str | Path,
    *,
    event_id: str = "GLE77",
    baseline_minutes: int = 60,
    baseline_delay_minutes: int = 5,
    window_minutes: int = 15,
    parameter_grid: list[dict[str, object]] | None = None,
) -> tuple[Path, Path, pd.DataFrame]:
    frame = load_ingest_table(input_path)
    config = load_station_alert_config(station_config_path)
    records: list[dict[str, object]] = []
    grid = generate_sensitivity_grid() if parameter_grid is None else parameter_grid
    for parameters in grid:
        features = compute_station_features(
            frame,
            station_n_sigma=config.station_n_sigma,
            default_n_sigma=config.default_n_sigma,
            baseline_minutes=baseline_minutes,
            baseline_delay_minutes=baseline_delay_minutes,
            extreme_spike_threshold_pct=config.extreme_spike_threshold_pct,
            alert_cooldown_minutes=int(parameters["station_cooldown_minutes"]),
            consecutive_exceedances_required=int(
                parameters["consecutive_exceedances"]
            ),
            qc_filtering=bool(parameters["qc_filtering"]),
        )
        station_summary, event_times = build_station_alert_summaries(features)
        alerts = compute_network_alerts(
            station_summary,
            event_times,
            window_minutes=window_minutes,
            min_stations=int(parameters["network_station_threshold"]),
            include_degraded=bool(parameters["include_degraded_stations"]),
            emit_all=True,
        )
        first = alerts.iloc[0] if not alerts.empty else None
        records.append(
            {
                **parameters,
                "detects_general_alert": first is not None,
                "general_alert_time": (
                    first["general_alert_time"] if first is not None else ""
                ),
                "network_alert_count": len(alerts),
                "extra_network_alert_count": max(len(alerts) - 1, 0),
                "triggering_stations": (
                    first["triggering_stations"] if first is not None else "[]"
                ),
                "usable_station_alerts_in_first_window": (
                    int(first["num_usable_station_alerts_in_window"])
                    if first is not None
                    else 0
                ),
            }
        )

    results = pd.DataFrame.from_records(records)
    baseline_mask = (
        results["consecutive_exceedances"].eq(3)
        & results["network_station_threshold"].eq(3)
        & results["station_cooldown_minutes"].eq(180)
        & ~results["include_degraded_stations"]
        & results["qc_filtering"]
    )
    baseline_time = str(results.loc[baseline_mask, "general_alert_time"].iloc[0])
    results["general_alert_time_changed"] = results["general_alert_time"].ne(
        baseline_time
    )
    results = results.loc[:, SENSITIVITY_COLUMNS]

    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    csv_path = destination / "sensitivity_summary.csv"
    report_path = destination / "sensitivity_report.md"
    results.to_csv(csv_path, index=False)

    changed = int(results["general_alert_time_changed"].sum())
    duplicate_cases = int(results["extra_network_alert_count"].gt(0).sum())
    unique_times = sorted(
        value for value in results["general_alert_time"].astype(str).unique() if value
    )
    detected = results[results["detects_general_alert"]].copy()
    least_permissive = _least_permissive_detection(detected)
    requires_two_stations = (
        not detected.empty
        and detected["network_station_threshold"].eq(2).all()
    )
    requires_two_consecutive = (
        not detected.empty and detected["consecutive_exceedances"].eq(2).all()
    )
    requires_degraded = (
        not detected.empty and detected["include_degraded_stations"].all()
    )
    requires_qc_disabled = (
        not detected.empty and not detected["qc_filtering"].any()
    )
    peak_rise_time = _network_rise_time(frame)
    plausible_text = _plausibility_text(least_permissive, peak_rise_time)
    lines = [
        f"# {event_id} Sensitivity Report",
        "",
        "This offline sensitivity run varies station persistence, network station count, cooldown, degraded-station inclusion, and QC filtering. It does not add FD, satellite, replay, or station-independence logic.",
        "",
        "## Baseline",
        "",
        "- Consecutive exceedances: 3",
        "- Network station threshold: 3",
        "- Station cooldown: 180 minutes",
        "- Include degraded stations: false",
        "- QC filtering: on",
        f"- General Alert time: {baseline_time or 'None'}",
        "",
        "## Outcomes",
        "",
        f"- Parameter combinations: {len(results)}",
        f"- Combinations with a changed General Alert time: {changed}",
        f"- Combinations with additional non-overlapping qualifying network alerts: {duplicate_cases}",
        f"- Distinct General Alert times: {', '.join(unique_times) if unique_times else 'None'}",
        "",
        "`extra_network_alert_count` counts qualifying non-overlapping windows after the first. The production baseline still emits only its earliest General Alert.",
        "",
        "## Baseline Trigger",
        "",
    ]
    baseline = results.loc[baseline_mask].iloc[0]
    lines.extend(
        [
            f"- Triggering stations: {', '.join(json.loads(baseline['triggering_stations']))}",
            f"- Usable station alerts in first window: {int(baseline['usable_station_alerts_in_first_window'])}",
            "",
        "## Detection Diagnostic",
            "",
            f"- Any parameter setting produces a General Alert: {'yes' if not detected.empty else 'no'}",
            "- Least-permissive ranking minimizes the number of relaxations from baseline, then prefers higher network and station persistence thresholds, longer cooldown, exclusion of degraded stations, and enabled QC.",
        ]
    )
    if least_permissive is None:
        lines.append("- Least permissive detecting setting: none")
    else:
        lines.extend(
            [
                "- Least permissive detecting setting: "
                f"consecutive={int(least_permissive['consecutive_exceedances'])}, "
                f"network stations={int(least_permissive['network_station_threshold'])}, "
                f"cooldown={int(least_permissive['station_cooldown_minutes'])} minutes, "
                f"include degraded={str(bool(least_permissive['include_degraded_stations'])).lower()}, "
                f"QC filtering={str(bool(least_permissive['qc_filtering'])).lower()}",
                f"- Detection time under that setting: {least_permissive['general_alert_time']}",
            ]
        )
    lines.extend(
        [
            f"- Detection requires a two-station network threshold: {'yes' if requires_two_stations else 'no'}",
            f"- Detection requires two consecutive exceedances: {'yes' if requires_two_consecutive else 'no'}",
            f"- Detection requires including degraded stations: {'yes' if requires_degraded else 'no'}",
            f"- Detection requires disabling QC: {'yes' if requires_qc_disabled else 'no'}",
            f"- Largest one-minute rise in the cross-station median trace: {_timestamp_or_none(peak_rise_time)}",
            f"- Detection time looks physically plausible: {plausible_text}",
            "",
            "Physical plausibility here is only a count-rate timing diagnostic: the selected alert must be within two hours of the largest one-minute rise in the cross-station median normalized trace. It is not satellite, asymptotic-direction, FD, or real-time validation.",
            "",
            "Full parameter results are in [sensitivity_summary.csv](sensitivity_summary.csv).",
        ]
    )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return csv_path, report_path, results


def _least_permissive_detection(detected: pd.DataFrame) -> pd.Series | None:
    if detected.empty:
        return None
    ranked = detected.copy()
    ranked["relaxation_count"] = (
        ranked["network_station_threshold"].lt(3).astype(int)
        + ranked["consecutive_exceedances"].lt(3).astype(int)
        + ranked["station_cooldown_minutes"].lt(180).astype(int)
        + ranked["include_degraded_stations"].astype(int)
        + (~ranked["qc_filtering"]).astype(int)
    )
    ranked = ranked.sort_values(
        [
            "relaxation_count",
            "network_station_threshold",
            "consecutive_exceedances",
            "station_cooldown_minutes",
            "include_degraded_stations",
            "qc_filtering",
            "general_alert_time",
        ],
        ascending=[True, False, False, False, True, False, True],
    )
    return ranked.iloc[0]


def _network_rise_time(frame: pd.DataFrame) -> pd.Timestamp | None:
    data = frame.copy()
    start = data["timestamp_utc"].min()
    baseline_end = start + pd.Timedelta(hours=6)
    baselines = (
        data[data["timestamp_utc"].between(start, baseline_end, inclusive="left")]
        .groupby("station", observed=True)["value"]
        .median()
    )
    data["baseline"] = data["station"].map(baselines)
    data["normalized_percent"] = 100.0 * (data["value"] / data["baseline"] - 1.0)
    network_trace = data.groupby("timestamp_utc", observed=True)[
        "normalized_percent"
    ].median()
    one_minute_rise = network_trace.diff()
    if one_minute_rise.dropna().empty:
        return None
    return pd.Timestamp(one_minute_rise.idxmax())


def _timestamp_or_none(value: pd.Timestamp | None) -> str:
    return "None" if value is None else value.isoformat()


def _plausibility_text(
    least_permissive: pd.Series | None, peak_rise_time: pd.Timestamp | None
) -> str:
    if least_permissive is None:
        return "not applicable because no setting detects the event"
    if peak_rise_time is None:
        return "indeterminate because a network rise time could not be calculated"
    detection_time = pd.Timestamp(least_permissive["general_alert_time"])
    delta = abs(detection_time - peak_rise_time)
    if delta <= pd.Timedelta(hours=2):
        return f"yes under the count-rate timing heuristic (offset {delta})"
    return f"no under the count-rate timing heuristic (offset {delta})"
