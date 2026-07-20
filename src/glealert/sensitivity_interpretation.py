from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .network_alerts import compute_network_alerts
from .nondetection import THRESHOLD_CAVEAT, build_station_diagnostics
from .reporting import load_ingest_table
from .station_alerts import (
    build_station_alert_summaries,
    compute_station_features,
    load_station_alert_config,
)


CASE_COLUMNS = [
    "case_id",
    "event_id",
    "consecutive_exceedances",
    "network_station_threshold",
    "station_cooldown_minutes",
    "include_degraded_stations",
    "qc_filtering",
    "general_alert_time",
    "triggering_stations",
    "triggering_station_times",
    "all_usable_station_alerts_in_window",
    "excluded_stations",
    "degraded_stations",
    "suppressed_duplicate_windows",
    "co_location_warning",
]


def select_least_permissive_detecting_cases(
    sensitivity: pd.DataFrame,
) -> pd.DataFrame:
    detected = sensitivity[sensitivity["detects_general_alert"].astype(bool)].copy()
    if detected.empty:
        return detected
    detected["relaxation_count"] = (
        detected["consecutive_exceedances"].lt(3).astype(int)
        + detected["network_station_threshold"].lt(3).astype(int)
        + detected["station_cooldown_minutes"].lt(180).astype(int)
        + detected["include_degraded_stations"].astype(bool).astype(int)
        + (~detected["qc_filtering"].astype(bool)).astype(int)
    )
    frontier = detected[
        detected["relaxation_count"].eq(detected["relaxation_count"].min())
    ].copy()
    frontier = frontier.sort_values(
        [
            "consecutive_exceedances",
            "network_station_threshold",
            "station_cooldown_minutes",
            "include_degraded_stations",
            "qc_filtering",
            "general_alert_time",
        ],
        ascending=[True, False, False, True, False, True],
    )
    return frontier.drop_duplicates(
        ["consecutive_exceedances", "network_station_threshold"], keep="first"
    ).reset_index(drop=True)


def _station_features_for_case(
    frame: pd.DataFrame,
    station_config_path: str | Path,
    case: pd.Series,
) -> pd.DataFrame:
    config = load_station_alert_config(station_config_path)
    return compute_station_features(
        frame,
        station_n_sigma=config.station_n_sigma,
        default_n_sigma=config.default_n_sigma,
        extreme_spike_threshold_pct=config.extreme_spike_threshold_pct,
        alert_cooldown_minutes=int(case["station_cooldown_minutes"]),
        consecutive_exceedances_required=int(case["consecutive_exceedances"]),
        qc_filtering=bool(case["qc_filtering"]),
    )


def _json_station_list(summary: pd.DataFrame, quality: str) -> str:
    stations = sorted(
        summary.loc[summary["quality_status"].eq(quality), "station"].astype(str)
    )
    return json.dumps(stations, separators=(",", ":"))


def _stations_from_event_json(value: str) -> set[str]:
    return {str(record["station"]) for record in json.loads(value)}


def _has_south_pole_pair(stations: set[str]) -> bool:
    return {"SOPO", "SOPB"}.issubset(stations)


def _near_miss_has_south_pole_pair(path: Path) -> bool:
    if not path.exists():
        return False
    windows = pd.read_csv(path)
    for column in [
        "usable_cleaned_events",
        "usable_or_degraded_cleaned_events",
        "raw_events",
    ]:
        if column not in windows:
            continue
        for value in windows[column].dropna().astype(str):
            if _has_south_pole_pair(_stations_from_event_json(value)):
                return True
    return False


def _case_station_evidence(
    case_features: pd.DataFrame,
    case_summary: pd.DataFrame,
    baseline_features: pd.DataFrame,
    two_features: pd.DataFrame,
    baseline_diagnostics: pd.DataFrame,
    alert_time: pd.Timestamp,
    triggering_stations: list[str],
) -> pd.DataFrame:
    baseline_max = baseline_features.groupby("station", observed=True)[
        "consecutive_exceedances"
    ].max()
    two_max = two_features.groupby("station", observed=True)[
        "consecutive_exceedances"
    ].max()
    rise = baseline_diagnostics.set_index("station")[
        "maximum_percent_rise_from_first_6h_baseline"
    ]
    quality = case_summary.set_index("station")["quality_status"]
    first_cleaned = case_summary.set_index("station")["first_cleaned_alert_event"]
    records: list[dict[str, object]] = []
    start = alert_time - pd.Timedelta(minutes=30)
    end = alert_time + pd.Timedelta(minutes=30)
    for station in triggering_stations:
        station_rows = case_features[
            case_features["station"].eq(station)
            & case_features["timestamp_utc"].between(start, end, inclusive="both")
        ]
        qc_removed = station_rows[
            station_rows["is_invalid_for_detector"] & station_rows["value"].notna()
        ]
        reasons = sorted(
            reason
            for reason in qc_removed["invalid_reason"].dropna().astype(str).unique()
            if reason
        )
        records.append(
            {
                "station": station,
                "quality_status": str(quality.get(station, "unknown")),
                "first_cleaned_station_alert_time": str(
                    first_cleaned.get(station, "") or ""
                ),
                "max_consecutive_exceedances_baseline": int(
                    baseline_max.get(station, 0)
                ),
                "max_consecutive_exceedances_two_setting": int(
                    two_max.get(station, 0)
                ),
                "max_percent_rise_event_window": float(rise.get(station, np.nan)),
                "qc_removed_within_30_minutes": not qc_removed.empty,
                "qc_removed_sample_count": len(qc_removed),
                "qc_removed_reasons": ", ".join(reasons),
            }
        )
    return pd.DataFrame.from_records(records)


def _plot_cases(
    event_id: str,
    plot_cases: list[dict[str, object]],
    output_path: Path,
) -> None:
    fig, axes = plt.subplots(
        len(plot_cases),
        1,
        figsize=(15, 5.5 * len(plot_cases)),
        squeeze=False,
        constrained_layout=True,
    )
    fig.patch.set_facecolor("white")
    for ax, item in zip(axes[:, 0], plot_cases):
        features = item["features"]
        alert = item["alert"]
        case_id = str(item["case_id"])
        if not isinstance(features, pd.DataFrame) or not isinstance(alert, pd.Series):
            raise TypeError("Invalid sensitivity plot case")
        alert_time = pd.Timestamp(alert["general_alert_time"])
        start = alert_time - pd.Timedelta(minutes=60)
        end = alert_time + pd.Timedelta(minutes=60)
        triggering = set(json.loads(alert["triggering_stations"]))
        window_stations = _stations_from_event_json(
            alert["all_usable_station_alerts_in_window"]
        )
        stations = sorted(window_stations | triggering)
        colors = plt.get_cmap("tab10")
        full_start = features["timestamp_utc"].min()
        baseline_end = full_start + pd.Timedelta(hours=6)
        for index, station in enumerate(stations):
            all_rows = features[features["station"].eq(station)]
            rows = all_rows[
                all_rows["timestamp_utc"].between(start, end, inclusive="both")
            ]
            reference = all_rows.loc[
                all_rows["timestamp_utc"].between(
                    full_start, baseline_end, inclusive="left"
                ),
                "detector_value",
            ].median()
            if pd.isna(reference) or reference == 0:
                continue
            detector = 100.0 * (rows["detector_value"] / reference - 1.0)
            threshold = 100.0 * (rows["threshold"] / reference - 1.0)
            color = colors(index % 10)
            is_trigger = station in triggering
            ax.plot(
                rows["timestamp_utc"],
                detector,
                color=color,
                linewidth=1.8 if is_trigger else 0.9,
                alpha=1.0 if is_trigger else 0.65,
                label=f"{station} detector{' (trigger)' if is_trigger else ''}",
            )
            ax.plot(
                rows["timestamp_utc"],
                threshold,
                color=color,
                linestyle="--",
                linewidth=1.0,
                alpha=0.8,
                label=f"{station} threshold",
            )
            exceedances = rows["exceeds_threshold"]
            ax.scatter(
                rows.loc[exceedances, "timestamp_utc"],
                detector.loc[exceedances],
                s=22,
                facecolors="none",
                edgecolors=[color],
                linewidths=0.8,
                zorder=4,
            )
            station_events = rows["station_alert_event"]
            ax.scatter(
                rows.loc[station_events, "timestamp_utc"],
                detector.loc[station_events],
                s=75,
                marker="*",
                color=color,
                edgecolors="black" if is_trigger else color,
                linewidths=0.5,
                zorder=5,
            )
        ax.axvline(alert_time, color="#7a1fa2", linewidth=1.4, label="General Alert")
        ax.axhline(0, color="#333333", linewidth=0.6)
        ax.set_xlim(start, end)
        ax.set(
            title=(
                f"{event_id} {case_id}: "
                f"{int(item['consecutive_exceedances'])} consecutive / "
                f"{int(item['network_station_threshold'])} stations"
            ),
            xlabel="UTC",
            ylabel="Change from first 6-hour median (%)",
        )
        ax.grid(axis="y", color="#dddddd", linewidth=0.5)
        handles, labels = ax.get_legend_handles_labels()
        deduplicated = dict(zip(labels, handles))
        ax.legend(
            deduplicated.values(),
            deduplicated.keys(),
            fontsize=7,
            ncol=2,
            loc="upper left",
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _conclusion_label(cases: pd.DataFrame) -> tuple[str, str]:
    persistence_route = bool(
        (
            cases["consecutive_exceedances"].lt(3)
            & cases["network_station_threshold"].ge(3)
        ).any()
    )
    station_route = bool(
        (
            cases["consecutive_exceedances"].ge(3)
            & cases["network_station_threshold"].lt(3)
        ).any()
    )
    quality_route = bool(
        cases["include_degraded_stations"].astype(bool).any()
        or (~cases["qc_filtering"].astype(bool)).any()
    )
    if quality_route and not persistence_route and not station_route:
        return (
            "baseline_nondetection_likely_due_to_quality",
            "Detection appears only after relaxing quality handling.",
        )
    if persistence_route and not station_route:
        return (
            "baseline_nondetection_likely_due_to_station_persistence",
            "A three-station detection appears after reducing station persistence from three to two consecutive exceedances.",
        )
    if station_route and not persistence_route:
        return (
            "baseline_nondetection_likely_due_to_station_set",
            "A detection appears only after reducing the required network multiplicity, indicating too few qualifying stations in the current station set.",
        )
    return (
        "inconclusive",
        "Equally permissive persistence and network-multiplicity routes detect the event, so one cause is not isolated.",
    )


def generate_sensitivity_interpretation(
    station_config_path: str | Path,
    *,
    data_root: str | Path = "data/processed",
    report_root: str | Path = "reports",
    event_ids: tuple[str, ...] = ("GLE72", "GLE74"),
) -> tuple[Path, Path, pd.DataFrame]:
    data_root = Path(data_root)
    report_root = Path(report_root)
    destination = report_root / "phase1_gle_baseline_v0"
    destination.mkdir(parents=True, exist_ok=True)
    case_records: list[dict[str, object]] = []
    event_sections: list[str] = []
    conclusion_records: list[tuple[str, str, str]] = []

    for event_id in event_ids:
        slug = event_id.lower()
        sensitivity_path = report_root / f"{slug}_sensitivity_v0/sensitivity_summary.csv"
        ingest_path = data_root / f"{slug}_revori_ingest_v0/nm_counts_1min.parquet"
        baseline_features_path = (
            data_root / f"{slug}_revori_station_alerts_v0/station_features.parquet"
        )
        baseline_summary_path = (
            report_root / f"{slug}_station_alerts_v0/station_alert_summary.csv"
        )
        sensitivity = pd.read_csv(sensitivity_path)
        selected = select_least_permissive_detecting_cases(sensitivity)
        frame = load_ingest_table(ingest_path)
        baseline_features = pd.read_parquet(baseline_features_path)
        baseline_features["timestamp_utc"] = pd.to_datetime(
            baseline_features["timestamp_utc"], utc=True
        )
        baseline_summary = pd.read_csv(baseline_summary_path)
        baseline_diagnostics = build_station_diagnostics(
            baseline_summary, baseline_features
        )
        two_case = pd.Series(
            {
                "station_cooldown_minutes": 180,
                "consecutive_exceedances": 2,
                "qc_filtering": True,
            }
        )
        two_features = _station_features_for_case(
            frame, station_config_path, two_case
        )
        plot_cases: list[dict[str, object]] = []
        station_evidence_by_case: dict[str, pd.DataFrame] = {}
        near_miss_pair = _near_miss_has_south_pole_pair(
            report_root
            / f"{slug}_network_alert_v0/nondetection_near_miss_windows.csv"
        )
        event_case_records: list[dict[str, object]] = []

        for case_index, case in selected.iterrows():
            case_id = f"{event_id}-C{case_index + 1}"
            features = _station_features_for_case(frame, station_config_path, case)
            station_summary, event_times = build_station_alert_summaries(features)
            alerts = compute_network_alerts(
                station_summary,
                event_times,
                min_stations=int(case["network_station_threshold"]),
                include_degraded=bool(case["include_degraded_stations"]),
                network_mode="continuous_benchmark",
                network_cooldown_minutes=360,
            )
            if alerts.empty:
                raise ValueError(f"Selected sensitivity case {case_id} did not detect")
            alert = alerts.iloc[0]
            expected_time = pd.Timestamp(case["general_alert_time"])
            if pd.Timestamp(alert["general_alert_time"]) != expected_time:
                raise ValueError(
                    f"Selected sensitivity case {case_id} changed alert time"
                )
            triggering_stations = list(json.loads(alert["triggering_stations"]))
            all_window_stations = _stations_from_event_json(
                alert["all_usable_station_alerts_in_window"]
            )
            co_location = _has_south_pole_pair(set(triggering_stations)) or _has_south_pole_pair(
                all_window_stations
            )
            record = {
                "case_id": case_id,
                "event_id": event_id,
                "consecutive_exceedances": int(case["consecutive_exceedances"]),
                "network_station_threshold": int(case["network_station_threshold"]),
                "station_cooldown_minutes": int(case["station_cooldown_minutes"]),
                "include_degraded_stations": bool(case["include_degraded_stations"]),
                "qc_filtering": bool(case["qc_filtering"]),
                "general_alert_time": alert["general_alert_time"],
                "triggering_stations": alert["triggering_stations"],
                "triggering_station_times": alert["triggering_station_times"],
                "all_usable_station_alerts_in_window": alert[
                    "all_usable_station_alerts_in_window"
                ],
                "excluded_stations": _json_station_list(station_summary, "exclude"),
                "degraded_stations": _json_station_list(station_summary, "degraded"),
                "suppressed_duplicate_windows": int(
                    alert["suppressed_duplicate_windows"]
                ),
                "co_location_warning": co_location,
            }
            case_records.append(record)
            event_case_records.append(record)
            evidence = _case_station_evidence(
                features,
                station_summary,
                baseline_features,
                two_features,
                baseline_diagnostics,
                pd.Timestamp(alert["general_alert_time"]),
                triggering_stations,
            )
            station_evidence_by_case[case_id] = evidence
            plot_cases.append(
                {
                    **record,
                    "features": features,
                    "alert": alert,
                }
            )

        plot_path = report_root / f"{slug}_sensitivity_v0/trigger_window_zoom.png"
        _plot_cases(event_id, plot_cases, plot_path)
        event_cases = pd.DataFrame.from_records(event_case_records)
        conclusion, explanation = _conclusion_label(event_cases)
        conclusion_records.append((event_id, conclusion, explanation))

        event_sections.extend(["", f"## {event_id}", ""])
        for record in event_case_records:
            case_id = str(record["case_id"])
            event_sections.extend(
                [
                    "",
                    f"### {case_id}",
                    "",
                    f"- Parameters: {record['consecutive_exceedances']} consecutive exceedances, {record['network_station_threshold']} stations, {record['station_cooldown_minutes']} minute station cooldown, include degraded `{str(record['include_degraded_stations']).lower()}`, QC filtering `{str(record['qc_filtering']).lower()}`.",
                    f"- General Alert time: {record['general_alert_time']}",
                    f"- Triggering stations: {', '.join(json.loads(record['triggering_stations']))}",
                    f"- Triggering station times: `{record['triggering_station_times']}`",
                    f"- All usable station alerts in the 15-minute window: `{record['all_usable_station_alerts_in_window']}`",
                    f"- Excluded stations: `{record['excluded_stations']}`",
                    f"- Degraded stations: `{record['degraded_stations']}`",
                    f"- Suppressed duplicate windows: {record['suppressed_duplicate_windows']}",
                    "",
                    "| Station | Quality | First cleaned alert | Max consecutive baseline | Max consecutive under 2-setting | Max event rise | QC removed within +/-30 min |",
                    "|---|---|---|---:|---:|---:|---|",
                ]
            )
            for row in station_evidence_by_case[case_id].itertuples(index=False):
                qc_text = (
                    f"yes ({row.qc_removed_sample_count}; {row.qc_removed_reasons or 'unspecified'})"
                    if row.qc_removed_within_30_minutes
                    else "no"
                )
                event_sections.append(
                    f"| {row.station} | {row.quality_status} | {row.first_cleaned_station_alert_time or 'None'} | "
                    f"{row.max_consecutive_exceedances_baseline} | {row.max_consecutive_exceedances_two_setting} | "
                    f"{row.max_percent_rise_event_window:.2f}% | {qc_text} |"
                )
            if record["co_location_warning"]:
                event_sections.extend(
                    [
                        "",
                        "**Co-location warning:** SOPO and SOPB both appear in this triggering or qualifying alert window. They are both South Pole stations and should not be interpreted as fully independent confirmations.",
                    ]
                )
        if near_miss_pair:
            event_sections.extend(
                [
                    "",
                    "**Near-miss co-location warning:** SOPO and SOPB also appear together in a baseline near-miss window.",
                ]
            )
        event_sections.extend(
            [
                "",
                f"[Trigger-window zoom plot](../{slug}_sensitivity_v0/trigger_window_zoom.png)",
            ]
        )

    cases_frame = pd.DataFrame.from_records(case_records, columns=CASE_COLUMNS)
    cases_path = destination / "sensitivity_interpretation_cases.csv"
    report_path = destination / "sensitivity_interpretation_report.md"
    cases_frame.to_csv(cases_path, index=False)
    lines = [
        "# Phase 1A Sensitivity Interpretation",
        "",
        "This report interprets the least-permissive detecting sensitivity cases for GLE72 and GLE74. It does not change production defaults or add FD, satellite, real-time replay, station-independence, or expanded-station-set logic.",
        "",
        "Baseline defaults remain three consecutive station exceedances and three distinct usable stations within 15 minutes.",
        "",
        "## Threshold Caveat",
        "",
        THRESHOLD_CAVEAT,
        "",
        "## Selection Method",
        "",
        "Cases minimize the number of relaxations from baseline. For each distinct persistence/network route, the report retains the longest tested station cooldown, excludes degraded stations, and keeps QC enabled.",
        *event_sections,
        "",
        "## Conclusions",
        "",
        "| Event | Conclusion label | Interpretation |",
        "|---|---|---|",
    ]
    for event_id, conclusion, explanation in conclusion_records:
        lines.append(f"| {event_id} | `{conclusion}` | {explanation} |")
    lines.extend(
        [
            "",
            "These labels are diagnostic, not claims about the published Alert Plus method. Co-location and provisional thresholds materially limit interpretation.",
            "",
            "Full case records are in [sensitivity_interpretation_cases.csv](sensitivity_interpretation_cases.csv).",
        ]
    )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path, cases_path, cases_frame
