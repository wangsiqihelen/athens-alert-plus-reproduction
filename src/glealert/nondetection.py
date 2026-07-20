from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


THRESHOLD_CAVEAT = (
    "Current runs use provisional n_sigma values. The station threshold report "
    "shows n_sigma = 2.5 for all 16 stations with no published source metadata. "
    "Therefore nondetections should not yet be interpreted as failures of the "
    "published Alert Plus method."
)
TABLE_A2_THRESHOLD_CAVEAT = (
    "This run uses published Table A2 station-dependent n_sigma values where "
    "Table A2 stations are available. However, not all 40 Table A2 "
    "station/instrument entries returned valid NMDB observations in this event "
    "window, so this remains an offline NMDB-available Table A2 reproduction, "
    "not a full Athens real-time replay."
)

NEAR_MISS_COLUMNS = [
    "window_start",
    "window_end",
    "diagnostic_types",
    "num_distinct_usable_cleaned_stations",
    "usable_cleaned_events",
    "num_distinct_usable_or_degraded_cleaned_stations",
    "usable_or_degraded_cleaned_events",
    "raw_event_count",
    "num_distinct_raw_event_stations",
    "raw_events",
    "cleaned_event_count",
    "would_trigger_with_two_station_threshold",
    "would_trigger_if_degraded_allowed",
    "three_raw_events_fewer_cleaned_events",
]


def _timestamp_text(value: object) -> str:
    return pd.Timestamp(value).isoformat()


def threshold_caveat_for_station_set(station_set: str | None) -> str:
    if station_set == "alert_plus_table_a2":
        return TABLE_A2_THRESHOLD_CAVEAT
    return THRESHOLD_CAVEAT


def _event_records(rows: pd.DataFrame) -> str:
    records = [
        {
            "station": str(row.station),
            "timestamp": _timestamp_text(row.timestamp_utc),
            "quality_status": str(row.quality_status),
        }
        for row in rows.sort_values(["timestamp_utc", "station"]).itertuples(
            index=False
        )
    ]
    return json.dumps(records, separators=(",", ":"))


def _prepare_events(
    station_summary: pd.DataFrame, features: pd.DataFrame
) -> pd.DataFrame:
    quality = station_summary.loc[:, ["station", "quality_status"]].copy()
    quality["station"] = quality["station"].astype(str).str.upper()
    quality["quality_status"] = quality["quality_status"].astype(str).str.lower()
    events = features.loc[
        features["station_alert_event_raw"] | features["station_alert_event"],
        [
            "station",
            "timestamp_utc",
            "station_alert_event_raw",
            "station_alert_event",
        ],
    ].copy()
    events["station"] = events["station"].astype(str).str.upper()
    events["timestamp_utc"] = pd.to_datetime(events["timestamp_utc"], utc=True)
    return events.merge(quality, on="station", how="left", validate="many_to_one")


def find_near_miss_windows(
    station_summary: pd.DataFrame,
    features: pd.DataFrame,
    *,
    window_minutes: int = 15,
) -> pd.DataFrame:
    if window_minutes <= 0:
        raise ValueError("window_minutes must be greater than zero")
    events = _prepare_events(station_summary, features)
    if events.empty:
        return pd.DataFrame(columns=NEAR_MISS_COLUMNS)
    duration = pd.Timedelta(minutes=window_minutes)
    records: list[dict[str, object]] = []
    for start in events["timestamp_utc"].drop_duplicates().sort_values():
        end = start + duration
        window = events[events["timestamp_utc"].between(start, end, inclusive="both")]
        cleaned = window[window["station_alert_event"]]
        raw = window[window["station_alert_event_raw"]]
        usable_cleaned = cleaned[cleaned["quality_status"].eq("usable")]
        eligible_cleaned = cleaned[
            cleaned["quality_status"].isin({"usable", "degraded"})
        ]
        usable_distinct = usable_cleaned.drop_duplicates("station")
        eligible_distinct = eligible_cleaned.drop_duplicates("station")
        diagnostic_types: list[str] = []
        if 1 <= len(usable_distinct) <= 2:
            diagnostic_types.append("one_or_two_usable_cleaned")
        if len(raw) >= 3 and len(cleaned) < 3:
            diagnostic_types.append("three_raw_events_fewer_cleaned")
        if len(eligible_distinct) >= 3 and len(usable_distinct) < 3:
            diagnostic_types.append("would_trigger_with_degraded")
        if len(usable_distinct) >= 2 and len(usable_distinct) < 3:
            diagnostic_types.append("would_trigger_with_two_station_threshold")
        if not diagnostic_types:
            continue
        records.append(
            {
                "window_start": _timestamp_text(start),
                "window_end": _timestamp_text(end),
                "diagnostic_types": ";".join(diagnostic_types),
                "num_distinct_usable_cleaned_stations": len(usable_distinct),
                "usable_cleaned_events": _event_records(usable_distinct),
                "num_distinct_usable_or_degraded_cleaned_stations": len(
                    eligible_distinct
                ),
                "usable_or_degraded_cleaned_events": _event_records(
                    eligible_distinct
                ),
                "raw_event_count": len(raw),
                "num_distinct_raw_event_stations": raw["station"].nunique(),
                "raw_events": _event_records(raw),
                "cleaned_event_count": len(cleaned),
                "would_trigger_with_two_station_threshold": len(usable_distinct)
                >= 2,
                "would_trigger_if_degraded_allowed": len(eligible_distinct) >= 3
                and len(usable_distinct) < 3,
                "three_raw_events_fewer_cleaned_events": len(raw) >= 3
                and len(cleaned) < 3,
            }
        )
    return pd.DataFrame.from_records(records, columns=NEAR_MISS_COLUMNS)


def build_station_diagnostics(
    station_summary: pd.DataFrame, features: pd.DataFrame
) -> pd.DataFrame:
    data = features.copy()
    data["timestamp_utc"] = pd.to_datetime(data["timestamp_utc"], utc=True)
    start = data["timestamp_utc"].min()
    baseline_end = start + pd.Timedelta(hours=6)
    baseline = (
        data[data["timestamp_utc"].between(start, baseline_end, inclusive="left")]
        .groupby("station", observed=True)["detector_value"]
        .median()
    )
    data["normalization_baseline"] = data["station"].map(baseline)
    data["percent_rise"] = 100.0 * (
        data["detector_value"] / data["normalization_baseline"] - 1.0
    )
    grouped = data.groupby("station", sort=True, observed=True)
    maximum_consecutive = grouped["consecutive_exceedances"].max()
    maximum_rise = grouped["percent_rise"].max()
    qc_candidate = (
        data["is_invalid_for_detector"]
        & data["is_extreme_one_minute_change"]
        & data["one_minute_pct_change"].gt(0)
        & data["value"].notna()
    )
    qc_candidate_counts = data.assign(qc_candidate=qc_candidate).groupby(
        "station", observed=True
    )["qc_candidate"].sum()
    result = station_summary.copy()
    result["maximum_consecutive_exceedances"] = result["station"].map(
        maximum_consecutive
    ).fillna(0).astype(int)
    result["maximum_percent_rise_from_first_6h_baseline"] = result["station"].map(
        maximum_rise
    )
    result["qc_removed_positive_extreme_candidates"] = result["station"].map(
        qc_candidate_counts
    ).fillna(0).astype(int)
    result["threshold_exceedances_without_cleaned_event"] = (
        result["threshold_exceedances"].gt(0)
        & result["cleaned_alert_events"].eq(0)
    )
    return result


def summarize_station_availability(station_summary: pd.DataFrame) -> dict[str, int]:
    statuses = station_summary["quality_status"].astype(str).str.lower()
    usable_count = int(statuses.eq("usable").sum())
    degraded_count = int(statuses.eq("degraded").sum())
    excluded_count = int(statuses.eq("exclude").sum())
    if "valid_values" in station_summary:
        unavailable_count = int(
            (statuses.eq("exclude") & station_summary["valid_values"].fillna(0).le(0)).sum()
        )
    else:
        unavailable_count = 0
    return {
        "usable": usable_count,
        "degraded": degraded_count,
        "exclude": excluded_count,
        "retrieved_excluded": max(0, excluded_count - unavailable_count),
        "unavailable": unavailable_count,
    }


def _write_timeline(
    event_id: str,
    station_summary: pd.DataFrame,
    features: pd.DataFrame,
    near_misses: pd.DataFrame,
    output_path: Path,
) -> None:
    events = _prepare_events(station_summary, features)
    stations = sorted(station_summary["station"].astype(str).str.upper())
    positions = {station: index for index, station in enumerate(stations)}
    fig, ax = plt.subplots(
        figsize=(14, max(5.0, 0.35 * len(stations) + 2.0)),
        constrained_layout=True,
    )
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    for row in near_misses.itertuples(index=False):
        ax.axvspan(
            pd.Timestamp(row.window_start),
            pd.Timestamp(row.window_end),
            color="#f0c36a",
            alpha=0.18,
            label="15-minute near-miss window",
        )
    raw = events[events["station_alert_event_raw"]]
    cleaned = events[events["station_alert_event"]]
    if not raw.empty:
        ax.scatter(
            raw["timestamp_utc"],
            raw["station"].map(positions),
            marker="x",
            s=48,
            color="#6a6a6a",
            label="Raw station event",
            zorder=4,
        )
    styles = {
        "usable": ("#156082", "o", "Usable cleaned event"),
        "degraded": ("#d88700", "^", "Degraded cleaned event"),
        "exclude": ("#b00020", "s", "Excluded cleaned event"),
    }
    for quality_status, (color, marker, label) in styles.items():
        rows = cleaned[cleaned["quality_status"].eq(quality_status)]
        if rows.empty:
            continue
        ax.scatter(
            rows["timestamp_utc"],
            rows["station"].map(positions),
            marker=marker,
            s=58,
            facecolors=color,
            edgecolors="white",
            linewidths=0.7,
            label=label,
            zorder=5,
        )
    ax.set_yticks(np.arange(len(stations)), labels=stations)
    ax.set_ylim(-0.5, len(stations) - 0.5)
    quality_by_station = station_summary.assign(
        station=station_summary["station"].astype(str).str.upper(),
        quality_status=station_summary["quality_status"].astype(str).str.lower(),
    ).set_index("station")["quality_status"]
    quality_colors = {"degraded": "#d88700", "exclude": "#b00020"}
    for label in ax.get_yticklabels():
        status = quality_by_station.get(label.get_text(), "usable")
        if status in quality_colors:
            label.set_color(quality_colors[status])
            label.set_fontweight("bold")
    for status, color in quality_colors.items():
        if quality_by_station.eq(status).any():
            ax.scatter(
                [],
                [],
                marker="s" if status == "exclude" else "^",
                color=color,
                label=f"{status.title()} station label",
            )
    ax.set(
        title=f"{event_id} nondetection station-alert timeline",
        xlabel="UTC",
        ylabel="Station",
    )
    ax.grid(axis="x", color="#dddddd", linewidth=0.5)
    if events.empty:
        ax.text(
            0.5,
            0.5,
            "No raw or cleaned station-alert events",
            ha="center",
            va="center",
            transform=ax.transAxes,
        )
    handles, labels = ax.get_legend_handles_labels()
    if handles:
        deduplicated = dict(zip(labels, handles))
        ax.legend(deduplicated.values(), deduplicated.keys(), loc="upper right")
    fig.savefig(
        output_path,
        dpi=160,
        bbox_inches="tight",
        facecolor="white",
        transparent=False,
    )
    plt.close(fig)


def generate_nondetection_diagnostics(
    event_id: str,
    station_summary_path: str | Path,
    station_features_path: str | Path,
    output_dir: str | Path,
    *,
    window_minutes: int = 15,
    station_set: str | None = None,
) -> tuple[Path, Path, Path, pd.DataFrame]:
    summary_path = Path(station_summary_path)
    features_path = Path(station_features_path)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    station_summary = pd.read_csv(summary_path)
    features = pd.read_parquet(features_path)
    features["timestamp_utc"] = pd.to_datetime(features["timestamp_utc"], utc=True)
    station_diagnostics = build_station_diagnostics(station_summary, features)
    near_misses = find_near_miss_windows(
        station_summary, features, window_minutes=window_minutes
    )
    near_miss_path = destination / "nondetection_near_miss_windows.csv"
    timeline_path = destination / "nondetection_timeline.png"
    report_path = destination / "nondetection_diagnostics.md"
    near_misses.to_csv(near_miss_path, index=False)
    _write_timeline(
        event_id, station_summary, features, near_misses, timeline_path
    )

    cleaned = features[features["station_alert_event"]]
    raw = features[features["station_alert_event_raw"]]
    availability = summarize_station_availability(station_summary)
    usable_count = availability["usable"]
    degraded_count = availability["degraded"]
    retrieved_excluded_count = availability["retrieved_excluded"]
    unavailable_count = availability["unavailable"]
    excluded_total = availability["exclude"]
    first_cleaned = (
        _timestamp_text(cleaned["timestamp_utc"].min()) if not cleaned.empty else "None"
    )
    without_events = station_diagnostics[
        station_diagnostics["threshold_exceedances_without_cleaned_event"]
    ]
    high_missing = station_diagnostics[
        station_diagnostics["missing_or_invalid_fraction"].gt(0.05)
    ]
    qc_removed = station_diagnostics[
        station_diagnostics["qc_removed_positive_extreme_candidates"].gt(0)
    ]
    station_times = (
        cleaned.groupby("station", observed=True)["timestamp_utc"]
        .apply(lambda values: ", ".join(_timestamp_text(value) for value in values))
        .to_dict()
    )
    type_counts = near_misses["diagnostic_types"].fillna("").astype(str)
    lines = [
        f"# {event_id} Nondetection Diagnostics",
        "",
        "## Baseline Outcome",
        "",
        "- General Alert: not detected",
        f"- Usable stations: {usable_count}",
        f"- Degraded stations: {degraded_count}",
        f"- Retrieved but excluded stations: {retrieved_excluded_count}",
        f"- Unavailable stations: {unavailable_count}",
        f"- Excluded-quality total: {excluded_total}",
        f"- Cleaned station-alert events: {len(cleaned)}",
        f"- First cleaned station-alert event: {first_cleaned}",
        f"- Raw station-alert events: {len(raw)}",
        f"- Raw events removed by cooldown: {len(raw) - len(cleaned)}",
        "",
        "## Station-Threshold Caveat",
        "",
        threshold_caveat_for_station_set(station_set),
        "",
        "## Station-Alert Times",
        "",
    ]
    if not station_times:
        lines.append("No cleaned station-alert events.")
    else:
        for station, timestamps in sorted(station_times.items()):
            lines.append(f"- {station}: {timestamps}")
    lines.extend(
        [
            "",
            "## Station Diagnostics",
            "",
            "| Station | Quality | Missing/invalid | Threshold exceedances | Max consecutive | Raw events | Cleaned events | Max rise from first 6h baseline | QC-removed positive extreme samples (full window) |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in station_diagnostics.itertuples(index=False):
        rise = row.maximum_percent_rise_from_first_6h_baseline
        rise_text = "N/A" if pd.isna(rise) else f"{rise:.2f}%"
        lines.append(
            f"| {row.station} | {row.quality_status} | {row.missing_or_invalid_fraction:.2%} | "
            f"{row.threshold_exceedances} | {row.maximum_consecutive_exceedances} | "
            f"{row.raw_alert_events} | {row.cleaned_alert_events} | {rise_text} | "
            f"{row.qc_removed_positive_extreme_candidates} |"
        )
    lines.extend(["", "### Threshold Exceedances Without a Cleaned Event", ""])
    if without_events.empty:
        lines.append("None.")
    else:
        for row in without_events.itertuples(index=False):
            lines.append(
                f"- {row.station}: {row.threshold_exceedances} exceedances; "
                f"maximum consecutive run {row.maximum_consecutive_exceedances}."
            )
    lines.extend(["", "### High Missing or Invalid Fraction", ""])
    if high_missing.empty:
        lines.append("No station exceeds 5% missing or invalid data.")
    else:
        for row in high_missing.itertuples(index=False):
            lines.append(
                f"- {row.station}: {row.missing_or_invalid_fraction:.2%} "
                f"(`{row.quality_status}`)."
            )
    lines.extend(["", "### QC Removed Positive Extreme Samples", ""])
    lines.append(
        "This is a full-window diagnostic, not an event-onset-only count. Samples "
        "listed here are positive extreme one-minute changes that were marked "
        "invalid for detector calculations anywhere in the event window."
    )
    if qc_removed.empty:
        lines.append("QC did not remove any such positive extreme samples.")
    else:
        for row in qc_removed.itertuples(index=False):
            lines.append(
                f"- {row.station}: {row.qc_removed_positive_extreme_candidates} "
                "sample(s) removed across the full event window."
            )
    lines.extend(
        [
            "",
            "## Near-Miss Windows",
            "",
            "These are sliding diagnostic windows starting at each raw or cleaned "
            "station-alert timestamp. They are not deduplicated physical episodes.",
            f"- Sliding windows with one or two distinct usable cleaned alerts: {int(type_counts.str.contains('one_or_two_usable_cleaned').sum())}",
            f"- Sliding windows with exactly two distinct usable cleaned alerts: {int(near_misses['num_distinct_usable_cleaned_stations'].eq(2).sum())}",
            f"- Sliding windows with at least three raw events but fewer than three cleaned events: {int(type_counts.str.contains('three_raw_events_fewer_cleaned').sum())}",
            f"- Sliding windows that would trigger if degraded stations were allowed: {int(type_counts.str.contains('would_trigger_with_degraded').sum())}",
            f"- Sliding windows that would trigger with a two-station network threshold: {int(type_counts.str.contains('would_trigger_with_two_station_threshold').sum())}",
            "",
            "See [nondetection_near_miss_windows.csv](nondetection_near_miss_windows.csv) for event details and [nondetection_timeline.png](nondetection_timeline.png) for the timeline.",
        ]
    )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path, near_miss_path, timeline_path, near_misses
