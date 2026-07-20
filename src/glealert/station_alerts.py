from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import yaml

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .reporting import load_ingest_table


FEATURE_COLUMNS = [
    "station",
    "timestamp_utc",
    "value",
    "detector_value",
    "is_invalid_nonpositive",
    "one_minute_pct_change",
    "is_extreme_one_minute_change",
    "is_isolated_spike",
    "is_invalid_for_detector",
    "invalid_reason",
    "baseline_mean",
    "baseline_std",
    "n_sigma",
    "threshold",
    "excess",
    "exceeds_threshold",
    "consecutive_exceedances",
    "station_alert_event_raw",
    "station_alert_event",
]
SUSPICIOUS_ALERT_COUNT = 20


@dataclass(frozen=True)
class StationSetConfig:
    name: str
    description: str
    stations: tuple[str, ...]
    station_n_sigma: dict[str, float]
    station_metadata: dict[str, dict[str, object]]
    n_sigma_source: str | None


@dataclass(frozen=True)
class StationAlertConfig:
    default_n_sigma: float
    extreme_spike_threshold_pct: float
    alert_cooldown_minutes: int
    station_n_sigma: dict[str, float]
    station_metadata: dict[str, dict[str, object]]
    default_station_set: str
    station_sets: dict[str, StationSetConfig]
    n_sigma_sources: dict[str, dict[str, object]]
    report_output: Path


def load_station_alert_config(path: str | Path) -> StationAlertConfig:
    payload = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    default = float(payload.get("default_n_sigma", 2.5))
    if default <= 0:
        raise ValueError("default_n_sigma must be greater than zero")
    extreme_threshold = float(payload.get("extreme_spike_threshold_pct", 20.0))
    cooldown_minutes = int(payload.get("alert_cooldown_minutes", 180))
    if extreme_threshold <= 0:
        raise ValueError("extreme_spike_threshold_pct must be greater than zero")
    if cooldown_minutes < 0:
        raise ValueError("alert_cooldown_minutes must not be negative")
    station_values: dict[str, float] = {}
    station_metadata: dict[str, dict[str, object]] = {}
    for station, settings in (payload.get("stations") or {}).items():
        station_name = str(station).upper()
        metadata = dict(settings) if isinstance(settings, dict) else {"n_sigma": settings}
        station_metadata[station_name] = metadata
        value = metadata.get("n_sigma")
        if value is None:
            continue
        n_sigma = float(value)
        if n_sigma <= 0:
            raise ValueError(f"n_sigma for {station} must be greater than zero")
        station_values[station_name] = n_sigma
    sources = {
        str(name): dict(settings)
        for name, settings in (payload.get("n_sigma_sources") or {}).items()
    }
    station_sets: dict[str, StationSetConfig] = {}
    for set_name, settings in (payload.get("station_sets") or {}).items():
        if not isinstance(settings, dict):
            raise ValueError(f"Station set {set_name} must be a mapping")
        set_stations = tuple(
            dict.fromkeys(str(station).upper() for station in settings.get("stations", []))
        )
        if not set_stations:
            raise ValueError(f"Station set {set_name} must contain stations")
        raw_configs = settings.get("station_configs")
        if raw_configs is None:
            set_metadata = {
                station: dict(station_metadata.get(station, {}))
                for station in set_stations
            }
        else:
            set_metadata = {
                str(station).upper(): dict(metadata)
                for station, metadata in raw_configs.items()
            }
        set_values: dict[str, float] = {}
        for station in set_stations:
            value = set_metadata.get(station, {}).get("n_sigma")
            if value is None:
                continue
            n_sigma = float(value)
            if n_sigma <= 0:
                raise ValueError(
                    f"n_sigma for {station} in {set_name} must be greater than zero"
                )
            set_values[station] = n_sigma
        source = settings.get("n_sigma_source")
        if source is not None and str(source) not in sources:
            raise ValueError(f"Unknown n_sigma source {source} for {set_name}")
        station_sets[str(set_name)] = StationSetConfig(
            name=str(set_name),
            description=str(settings.get("description", "")),
            stations=set_stations,
            station_n_sigma=set_values,
            station_metadata=set_metadata,
            n_sigma_source=None if source is None else str(source),
        )
    default_station_set = str(payload.get("default_station_set", "debug_16"))
    if station_sets and default_station_set not in station_sets:
        raise ValueError(f"Unknown default station set {default_station_set}")
    return StationAlertConfig(
        default_n_sigma=default,
        extreme_spike_threshold_pct=extreme_threshold,
        alert_cooldown_minutes=cooldown_minutes,
        station_n_sigma=station_values,
        station_metadata=station_metadata,
        default_station_set=default_station_set,
        station_sets=station_sets,
        n_sigma_sources=sources,
        report_output=Path(payload.get("report_output", "reports/station_alerts")),
    )


def resolve_station_set(
    config: StationAlertConfig, station_set: str | None = None
) -> StationSetConfig:
    selected_name = config.default_station_set if station_set is None else station_set
    if selected_name in config.station_sets:
        return config.station_sets[selected_name]
    if station_set is not None or config.station_sets:
        raise ValueError(f"Unknown station set {selected_name}")
    return StationSetConfig(
        name=selected_name,
        description="legacy station configuration",
        stations=tuple(config.station_n_sigma),
        station_n_sigma=config.station_n_sigma,
        station_metadata=config.station_metadata,
        n_sigma_source=None,
    )


def _complete_minute_grid(frame: pd.DataFrame) -> pd.DataFrame:
    data = frame.loc[:, ["station", "timestamp_utc", "value"]].copy()
    data["station"] = data["station"].astype("string").str.upper()
    data["timestamp_utc"] = pd.to_datetime(data["timestamp_utc"], utc=True, errors="raise")
    data["value"] = pd.to_numeric(data["value"], errors="coerce").astype("Float64")
    if data.empty:
        raise ValueError("Input table is empty")
    if data[["station", "timestamp_utc"]].duplicated().any():
        raise ValueError("Input contains duplicate station/timestamp rows")
    timestamps = pd.date_range(
        data["timestamp_utc"].min(),
        data["timestamp_utc"].max(),
        freq="1min",
        tz="UTC",
    )
    stations = sorted(data["station"].dropna().unique())
    index = pd.MultiIndex.from_product(
        [stations, timestamps], names=["station", "timestamp_utc"]
    )
    return (
        data.set_index(["station", "timestamp_utc"])[["value"]]
        .reindex(index)
        .reset_index()
    )


def _consecutive_true(values: pd.Series) -> pd.Series:
    result = np.zeros(len(values), dtype=np.int32)
    count = 0
    for index, is_true in enumerate(values.to_numpy(dtype=bool)):
        count = count + 1 if is_true else 0
        result[index] = count
    return pd.Series(result, index=values.index, dtype="int32")


def _apply_event_cooldown(
    raw_events: pd.Series,
    timestamps: pd.Series,
    cooldown_minutes: int,
) -> pd.Series:
    cleaned = np.zeros(len(raw_events), dtype=bool)
    last_event: pd.Timestamp | None = None
    cooldown = pd.Timedelta(minutes=cooldown_minutes)
    for index, (is_event, timestamp) in enumerate(zip(raw_events, timestamps)):
        if not is_event:
            continue
        current = pd.Timestamp(timestamp)
        if last_event is None or current - last_event >= cooldown:
            cleaned[index] = True
            last_event = current
    return pd.Series(cleaned, index=raw_events.index, dtype=bool)


def compute_station_features(
    frame: pd.DataFrame,
    *,
    station_n_sigma: dict[str, float] | None = None,
    default_n_sigma: float = 2.5,
    baseline_minutes: int = 60,
    baseline_delay_minutes: int = 5,
    extreme_spike_threshold_pct: float = 20.0,
    alert_cooldown_minutes: int = 180,
    consecutive_exceedances_required: int = 3,
    qc_filtering: bool = True,
) -> pd.DataFrame:
    if default_n_sigma <= 0:
        raise ValueError("default_n_sigma must be greater than zero")
    if baseline_minutes < 2:
        raise ValueError("baseline_minutes must be at least 2")
    if baseline_delay_minutes < 0:
        raise ValueError("baseline_delay_minutes must not be negative")
    if extreme_spike_threshold_pct <= 0:
        raise ValueError("extreme_spike_threshold_pct must be greater than zero")
    if alert_cooldown_minutes < 0:
        raise ValueError("alert_cooldown_minutes must not be negative")
    if consecutive_exceedances_required < 1:
        raise ValueError("consecutive_exceedances_required must be at least 1")
    overrides = {
        station.upper(): float(value) for station, value in (station_n_sigma or {}).items()
    }
    if any(value <= 0 for value in overrides.values()):
        raise ValueError("Station n_sigma values must be greater than zero")

    grid = _complete_minute_grid(frame)
    station_frames: list[pd.DataFrame] = []
    shift_minutes = baseline_delay_minutes + 1
    for station, rows in grid.groupby("station", sort=True, observed=True):
        station_frame = rows.copy().reset_index(drop=True)
        raw_values = station_frame["value"].astype("float64")
        station_frame["is_invalid_nonpositive"] = raw_values.notna() & raw_values.le(0)
        positive_candidate = raw_values.mask(station_frame["is_invalid_nonpositive"])
        previous_candidate = positive_candidate.shift(1)
        next_candidate = positive_candidate.shift(-1)
        station_frame["one_minute_pct_change"] = 100.0 * (
            positive_candidate / previous_candidate - 1.0
        )
        station_frame["is_extreme_one_minute_change"] = (
            station_frame["one_minute_pct_change"].abs()
            > extreme_spike_threshold_pct
        ).fillna(False)

        neighbor_median = pd.concat(
            [previous_candidate, next_candidate], axis=1
        ).median(axis=1, skipna=False)
        differs_from_neighbors_pct = 100.0 * (
            positive_candidate / neighbor_median - 1.0
        ).abs()
        following_return_pct = 100.0 * (
            next_candidate / previous_candidate - 1.0
        ).abs()
        station_frame["is_isolated_spike"] = (
            station_frame["is_extreme_one_minute_change"]
            & previous_candidate.notna()
            & next_candidate.notna()
            & differs_from_neighbors_pct.gt(extreme_spike_threshold_pct)
            & following_return_pct.le(extreme_spike_threshold_pct)
        )

        intrinsic_invalid = (
            raw_values.isna()
            | station_frame["is_invalid_nonpositive"]
            | station_frame["is_isolated_spike"]
        )
        quality_status = _quality_status(float(intrinsic_invalid.mean()))
        detector_invalid = raw_values.isna() | station_frame["is_invalid_nonpositive"]
        if qc_filtering:
            detector_invalid = detector_invalid | station_frame["is_isolated_spike"]
        station_frame["is_invalid_for_detector"] = detector_invalid.copy()
        invalid_reason = pd.Series("", index=station_frame.index, dtype="string")
        invalid_reason.loc[raw_values.isna()] = "missing"
        invalid_reason.loc[station_frame["is_invalid_nonpositive"]] = "nonpositive"
        invalid_reason.loc[
            station_frame["is_isolated_spike"] & qc_filtering
        ] = "isolated_spike"
        if quality_status == "exclude" and qc_filtering:
            newly_excluded = ~station_frame["is_invalid_for_detector"]
            station_frame.loc[newly_excluded, "is_invalid_for_detector"] = True
            invalid_reason.loc[newly_excluded] = "station_excluded"
        station_frame["invalid_reason"] = invalid_reason
        station_frame["detector_value"] = positive_candidate.mask(
            station_frame["is_invalid_for_detector"]
        )
        historical = station_frame["detector_value"].shift(shift_minutes)
        rolling = historical.rolling(
            window=baseline_minutes,
            min_periods=baseline_minutes,
        )
        station_frame["baseline_mean"] = rolling.mean()
        station_frame["baseline_std"] = rolling.std(ddof=1)
        station_frame["n_sigma"] = overrides.get(str(station), default_n_sigma)
        station_frame["threshold"] = (
            station_frame["baseline_mean"]
            + station_frame["n_sigma"] * station_frame["baseline_std"]
        )
        station_frame["excess"] = (
            station_frame["detector_value"] - station_frame["threshold"]
        )
        finite = (
            np.isfinite(station_frame["detector_value"])
            & np.isfinite(station_frame["baseline_mean"])
            & np.isfinite(station_frame["baseline_std"])
            & np.isfinite(station_frame["threshold"])
        )
        station_frame["exceeds_threshold"] = (
            finite
            & (station_frame["detector_value"] > station_frame["threshold"])
        ).astype(bool)
        station_frame["consecutive_exceedances"] = _consecutive_true(
            station_frame["exceeds_threshold"]
        )
        station_frame["station_alert_event_raw"] = station_frame[
            "consecutive_exceedances"
        ].eq(consecutive_exceedances_required)
        station_frame["station_alert_event"] = _apply_event_cooldown(
            station_frame["station_alert_event_raw"],
            station_frame["timestamp_utc"],
            alert_cooldown_minutes,
        )
        station_frames.append(station_frame.loc[:, FEATURE_COLUMNS])

    features = pd.concat(station_frames, ignore_index=True)
    features["value"] = features["value"].astype("Float64")
    features["detector_value"] = features["detector_value"].astype("Float64")
    return features.sort_values(["station", "timestamp_utc"], ignore_index=True)


def _timestamp_text(value: object) -> str:
    return "" if pd.isna(value) else pd.Timestamp(value).isoformat()


def _quality_status(missing_or_invalid_fraction: float) -> str:
    if missing_or_invalid_fraction <= 0.05:
        return "usable"
    if missing_or_invalid_fraction <= 0.25:
        return "degraded"
    return "exclude"


def build_station_alert_summaries(
    features: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    records: list[dict[str, object]] = []
    for station, rows in features.groupby("station", sort=True, observed=True):
        raw_events = rows[rows["station_alert_event_raw"]]
        cleaned_events = rows[rows["station_alert_event"]]
        missing_fraction = float(rows["value"].isna().mean())
        intrinsic_invalid = (
            rows["value"].isna()
            | rows["is_invalid_nonpositive"]
            | rows["is_isolated_spike"]
        )
        missing_or_invalid_fraction = float(intrinsic_invalid.mean())
        extreme_positive = (
            rows["is_extreme_one_minute_change"]
            & rows["one_minute_pct_change"].gt(0)
        )
        extreme_positive_kept = extreme_positive & rows["detector_value"].notna()
        cleaned_event_count = len(cleaned_events)
        records.append(
            {
                "station": station,
                "n_sigma": float(rows["n_sigma"].iloc[0]),
                "total_minutes": len(rows),
                "valid_values": int(rows["value"].notna().sum()),
                "missing_values": int(rows["value"].isna().sum()),
                "missing_fraction": missing_fraction,
                "invalid_nonpositive_count": int(
                    rows["is_invalid_nonpositive"].sum()
                ),
                "extreme_spike_count": int(
                    rows["is_extreme_one_minute_change"].sum()
                ),
                "extreme_one_minute_change_count": int(
                    rows["is_extreme_one_minute_change"].sum()
                ),
                "extreme_positive_kept_valid_count": int(
                    extreme_positive_kept.sum()
                ),
                "isolated_spike_count": int(rows["is_isolated_spike"].sum()),
                "invalid_for_detector_count": int(
                    rows["is_invalid_for_detector"].sum()
                ),
                "missing_or_invalid_fraction": missing_or_invalid_fraction,
                "quality_status": _quality_status(missing_or_invalid_fraction),
                "valid_baselines": int(rows["threshold"].notna().sum()),
                "threshold_exceedances": int(rows["exceeds_threshold"].sum()),
                "raw_alert_events": len(raw_events),
                "cleaned_alert_events": cleaned_event_count,
                "first_cleaned_alert_event": _timestamp_text(
                    cleaned_events["timestamp_utc"].min()
                ),
                "last_cleaned_alert_event": _timestamp_text(
                    cleaned_events["timestamp_utc"].max()
                ),
                "suspicious_excessive_alerts": (
                    cleaned_event_count > SUSPICIOUS_ALERT_COUNT
                ),
            }
        )
    summary = pd.DataFrame.from_records(records)
    times = features.loc[
        features["station_alert_event_raw"],
        [
            "station",
            "timestamp_utc",
            "value",
            "detector_value",
            "baseline_mean",
            "baseline_std",
            "n_sigma",
            "threshold",
            "excess",
            "consecutive_exceedances",
            "station_alert_event_raw",
            "station_alert_event",
        ],
    ].reset_index(drop=True)
    return summary, times


def _plot_station_thresholds(
    features: pd.DataFrame,
    output_dir: Path,
    *,
    normalization_hours: float = 6.0,
    zoom_start: pd.Timestamp | None = None,
    zoom_end: pd.Timestamp | None = None,
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    start = features["timestamp_utc"].min()
    baseline_end = start + pd.Timedelta(hours=normalization_hours)
    paths: list[Path] = []
    for station, all_rows in features.groupby("station", sort=True, observed=True):
        all_rows = all_rows.copy()
        reference_values = all_rows.loc[
            (all_rows["timestamp_utc"] >= start)
            & (all_rows["timestamp_utc"] < baseline_end),
            "detector_value",
        ].dropna()
        reference = (
            reference_values.median() if not reference_values.empty else np.nan
        )
        if pd.isna(reference) or reference == 0:
            raw_reference_values = all_rows.loc[
                (all_rows["timestamp_utc"] >= start)
                & (all_rows["timestamp_utc"] < baseline_end)
                & all_rows["value"].gt(0),
                "value",
            ].dropna()
            reference = (
                raw_reference_values.median()
                if not raw_reference_values.empty
                else np.nan
            )
        rows = all_rows
        if zoom_start is not None:
            rows = rows[rows["timestamp_utc"] >= zoom_start]
        if zoom_end is not None:
            rows = rows[rows["timestamp_utc"] <= zoom_end]
        if pd.isna(reference) or reference == 0:
            detector_percent = pd.Series(np.nan, index=rows.index)
            raw_percent = pd.Series(np.nan, index=rows.index)
            baseline_percent = pd.Series(np.nan, index=rows.index)
            threshold_percent = pd.Series(np.nan, index=rows.index)
        else:
            detector_percent = 100.0 * (rows["detector_value"] / reference - 1.0)
            raw_percent = 100.0 * (rows["value"] / reference - 1.0)
            baseline_percent = 100.0 * (rows["baseline_mean"] / reference - 1.0)
            threshold_percent = 100.0 * (rows["threshold"] / reference - 1.0)

        fig, ax = plt.subplots(figsize=(13, 5), constrained_layout=True)
        if detector_percent.notna().any():
            ax.plot(rows["timestamp_utc"], detector_percent, color="#156082", linewidth=0.8, label="Detector count rate")
        else:
            ax.plot(
                rows["timestamp_utc"],
                raw_percent,
                color="#87939a",
                linewidth=0.7,
                label="Raw count rate (station excluded)",
            )
        ax.plot(rows["timestamp_utc"], baseline_percent, color="#6a6a6a", linewidth=1.0, label="Rolling baseline")
        ax.plot(rows["timestamp_utc"], threshold_percent, color="#c43c39", linewidth=1.0, label="Threshold")
        exceedances = rows["exceeds_threshold"]
        ax.scatter(
            rows.loc[exceedances, "timestamp_utc"],
            detector_percent.loc[exceedances],
            s=10,
            facecolors="none",
            edgecolors="#d88700",
            linewidths=0.7,
            label="Exceeds threshold",
            zorder=4,
        )
        invalid_nonpositive = rows["is_invalid_nonpositive"]
        ax.scatter(
            rows.loc[invalid_nonpositive, "timestamp_utc"],
            raw_percent.loc[invalid_nonpositive],
            s=28,
            marker="x",
            color="#b00020",
            linewidths=1.0,
            label="Invalid nonpositive",
            zorder=5,
        )
        extreme_kept = (
            rows["is_extreme_one_minute_change"]
            & ~rows["is_isolated_spike"]
            & rows["detector_value"].notna()
        )
        ax.scatter(
            rows.loc[extreme_kept, "timestamp_utc"],
            raw_percent.loc[extreme_kept],
            s=24,
            marker="^",
            facecolors="none",
            edgecolors="#17823b",
            linewidths=0.9,
            label="Extreme change kept valid",
            zorder=5,
        )
        isolated = rows["is_isolated_spike"]
        ax.scatter(
            rows.loc[isolated, "timestamp_utc"],
            raw_percent.loc[isolated],
            s=28,
            marker="D",
            facecolors="none",
            edgecolors="#d24f9f",
            linewidths=1.0,
            label="Invalid isolated spike",
            zorder=5,
        )
        events = rows["station_alert_event"]
        ax.scatter(
            rows.loc[events, "timestamp_utc"],
            detector_percent.loc[events],
            s=70,
            marker="*",
            color="#7a1fa2",
            label="Station alert event",
            zorder=5,
        )
        ax.axhline(0, color="#333333", linewidth=0.6)
        if not rows.empty:
            ax.set_xlim(rows["timestamp_utc"].min(), rows["timestamp_utc"].max())
        title_suffix = " (09:30-11:30 UTC)" if zoom_start is not None else ""
        ax.set(
            title=f"{station} station threshold diagnostics{title_suffix}",
            xlabel="UTC",
            ylabel="Change from first 6-hour median (%)",
        )
        ax.grid(axis="y", color="#dddddd", linewidth=0.5)
        ax.legend(loc="upper right", fontsize=7, ncol=2)
        output_path = output_dir / f"{station}.png"
        fig.savefig(output_path, dpi=160, bbox_inches="tight")
        plt.close(fig)
        paths.append(output_path)
    return paths


def _write_station_alert_report(
    report_dir: Path,
    input_path: Path,
    config_path: Path,
    feature_path: Path,
    summary: pd.DataFrame,
    *,
    baseline_minutes: int,
    baseline_delay_minutes: int,
    default_n_sigma: float,
    extreme_spike_threshold_pct: float,
    alert_cooldown_minutes: int,
    consecutive_exceedances_required: int,
    event_id: str,
    has_zoom_plots: bool,
) -> Path:
    report_path = report_dir / "station_alert_qc_report.md"
    quality_issues = summary[summary["quality_status"] != "usable"]
    suspicious = summary[summary["suspicious_excessive_alerts"]]
    total_extreme_positive_kept = int(
        summary["extreme_positive_kept_valid_count"].sum()
    )
    total_isolated_spikes = int(summary["isolated_spike_count"].sum())
    lines = [
        f"# {event_id} Station Alert QC Report",
        "",
        "## Configuration",
        "",
        f"- Input: `{input_path}`",
        f"- Station configuration: `{config_path}`",
        f"- Features: `{feature_path}`",
        f"- Baseline window: {baseline_minutes} minutes",
        f"- Baseline delay: {baseline_delay_minutes} minutes",
        f"- Effective window at `t`: `[t-{baseline_minutes + baseline_delay_minutes}, t-{baseline_delay_minutes + 1}]`",
        f"- Default n_sigma: {default_n_sigma:g}",
        f"- Extreme one-minute change threshold: {extreme_spike_threshold_pct:g}%",
        f"- Station alert cooldown: {alert_cooldown_minutes} minutes",
        f"- Consecutive exceedances required: {consecutive_exceedances_required}",
        "- Standard deviation: sample standard deviation (`ddof=1`)",
        f"- A baseline is valid only when all {baseline_minutes} required one-minute values are present.",
        "- Missing or invalid values reset consecutive exceedances.",
        "- Raw `value` is preserved. Nonpositive values and isolated spikes are removed from `detector_value`.",
        "- Sustained extreme positive rises remain valid unless station quality is `exclude`.",
        "- No network-level, General Alert, or FD logic is included.",
        "",
        "## Outputs",
        "",
        "- [Station summary](station_alert_summary.csv)",
        "- [Station alert times](station_alert_times.csv)",
        "- [Per-station threshold plots](per_station_thresholds/)",
        "",
        "## Extreme-Change QC Outcome",
        "",
        f"- Extreme positive samples kept valid: {total_extreme_positive_kept}",
        f"- Isolated spikes invalidated: {total_isolated_spikes}",
        "",
        "## Station Results",
        "",
        "| Station | Nonpositive | Extreme | Extreme positive kept | Isolated | Missing/invalid | Raw events | Cleaned events | First cleaned event | Quality |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    if has_zoom_plots:
        for index, line in enumerate(lines):
            if line == "- [Per-station threshold plots](per_station_thresholds/)":
                lines.insert(index + 1, "- [Zoomed threshold plots](per_station_thresholds_zoomed/)")
                break
    for row in summary.itertuples(index=False):
        lines.append(
            f"| {row.station} | {row.invalid_nonpositive_count} | {row.extreme_one_minute_change_count} | "
            f"{row.extreme_positive_kept_valid_count} | {row.isolated_spike_count} | "
            f"{row.missing_or_invalid_fraction:.2%} | {row.raw_alert_events} | "
            f"{row.cleaned_alert_events} | {row.first_cleaned_alert_event or 'None'} | "
            f"{row.quality_status} |"
        )
    lines.extend(["", "## Station Quality", ""])
    lines.append(
        "Quality is `usable` at <=5% missing/invalid, `degraded` above 5% through 25%, "
        "and `exclude` above 25%. This milestone reports status but does not apply network logic."
    )
    if quality_issues.empty:
        lines.append("All stations are usable.")
    else:
        for row in quality_issues.itertuples(index=False):
            lines.append(
                f"- {row.station}: `{row.quality_status}` with "
                f"{row.missing_or_invalid_fraction:.2%} missing or invalid samples."
            )
    lines.extend(["", "## Excessive Alert Count Check", ""])
    lines.append(
        f"Stations are flagged here when they have more than {SUSPICIOUS_ALERT_COUNT} "
        "cleaned station alert events in this 72-hour file."
    )
    if suspicious.empty:
        lines.append("No station crossed that QC threshold.")
    else:
        for row in suspicious.itertuples(index=False):
            lines.append(f"- {row.station}: {row.cleaned_alert_events} cleaned alert events.")
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path


def run_station_alerts(
    input_path: str | Path,
    config_path: str | Path,
    output_dir: str | Path,
    *,
    baseline_minutes: int = 60,
    baseline_delay_minutes: int = 5,
    default_n_sigma: float | None = None,
    extreme_spike_threshold_pct: float | None = None,
    alert_cooldown_minutes: int | None = None,
    consecutive_exceedances_required: int = 3,
    qc_filtering: bool = True,
    report_output: str | Path | None = None,
    event_id: str = "GLE77",
    zoom_start: pd.Timestamp | None = pd.Timestamp("2025-11-11T09:30:00Z"),
    zoom_end: pd.Timestamp | None = pd.Timestamp("2025-11-11T11:30:00Z"),
    station_set: str | None = None,
) -> tuple[Path, Path, pd.DataFrame, pd.DataFrame]:
    source = Path(input_path)
    station_config_path = Path(config_path)
    destination = Path(output_dir)
    config = load_station_alert_config(station_config_path)
    selected_station_set = resolve_station_set(config, station_set)
    effective_default = (
        config.default_n_sigma if default_n_sigma is None else default_n_sigma
    )
    effective_extreme_threshold = (
        config.extreme_spike_threshold_pct
        if extreme_spike_threshold_pct is None
        else extreme_spike_threshold_pct
    )
    effective_cooldown = (
        config.alert_cooldown_minutes
        if alert_cooldown_minutes is None
        else alert_cooldown_minutes
    )
    frame = load_ingest_table(source)
    features = compute_station_features(
        frame,
        station_n_sigma=selected_station_set.station_n_sigma,
        default_n_sigma=effective_default,
        baseline_minutes=baseline_minutes,
        baseline_delay_minutes=baseline_delay_minutes,
        extreme_spike_threshold_pct=effective_extreme_threshold,
        alert_cooldown_minutes=effective_cooldown,
        consecutive_exceedances_required=consecutive_exceedances_required,
        qc_filtering=qc_filtering,
    )
    destination.mkdir(parents=True, exist_ok=True)
    feature_path = destination / "station_features.parquet"
    features.to_parquet(feature_path, index=False)

    report_dir = config.report_output if report_output is None else Path(report_output)
    report_dir.mkdir(parents=True, exist_ok=True)
    summary, event_times = build_station_alert_summaries(features)
    summary.to_csv(report_dir / "station_alert_summary.csv", index=False)
    event_times.to_csv(report_dir / "station_alert_times.csv", index=False)
    _plot_station_thresholds(features, report_dir / "per_station_thresholds")
    has_zoom_plots = zoom_start is not None and zoom_end is not None
    if has_zoom_plots:
        _plot_station_thresholds(
            features,
            report_dir / "per_station_thresholds_zoomed",
            zoom_start=zoom_start,
            zoom_end=zoom_end,
        )
    report_path = _write_station_alert_report(
        report_dir,
        source,
        station_config_path,
        feature_path,
        summary,
        baseline_minutes=baseline_minutes,
        baseline_delay_minutes=baseline_delay_minutes,
        default_n_sigma=effective_default,
        extreme_spike_threshold_pct=effective_extreme_threshold,
        alert_cooldown_minutes=effective_cooldown,
        consecutive_exceedances_required=consecutive_exceedances_required,
        event_id=event_id,
        has_zoom_plots=has_zoom_plots,
    )
    return feature_path, report_path, summary, event_times
