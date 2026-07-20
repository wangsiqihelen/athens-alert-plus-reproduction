from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402


REQUIRED_COLUMNS = {"station", "timestamp_utc", "value"}
COVERAGE_COLUMNS = [
    "overall_row_count",
    "station_count",
    "start_timestamp_utc",
    "end_timestamp_utc",
    "expected_minutes_per_station",
    "total_missing_observations",
    "missing_fraction",
]
STATION_COLUMNS = [
    "station",
    "expected_minutes",
    "observed_minutes",
    "missing_minutes",
    "missing_fraction",
    "first_valid_timestamp",
    "last_valid_timestamp",
]


def load_ingest_table(path: str | Path) -> pd.DataFrame:
    frame = pd.read_parquet(path)
    missing_columns = REQUIRED_COLUMNS.difference(frame.columns)
    if missing_columns:
        raise ValueError(f"Input is missing required columns: {sorted(missing_columns)}")
    frame = frame.loc[:, ["station", "timestamp_utc", "value"]].copy()
    frame["station"] = frame["station"].astype("string")
    frame["timestamp_utc"] = pd.to_datetime(frame["timestamp_utc"], utc=True, errors="raise")
    frame["value"] = pd.to_numeric(frame["value"], errors="coerce").astype("Float64")
    if frame.empty:
        raise ValueError("Input table is empty")
    if frame[["station", "timestamp_utc"]].duplicated().any():
        raise ValueError("Input contains duplicate station/timestamp rows")
    return frame.sort_values(["station", "timestamp_utc"], ignore_index=True)


def _timestamp_text(value: pd.Timestamp | object) -> str:
    if pd.isna(value):
        return ""
    return pd.Timestamp(value).isoformat()


def calculate_coverage_summaries(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Calculate coverage against the complete inclusive one-minute file span."""
    data = frame.loc[:, ["station", "timestamp_utc", "value"]].copy()
    data["timestamp_utc"] = pd.to_datetime(data["timestamp_utc"], utc=True, errors="raise")
    data["value"] = pd.to_numeric(data["value"], errors="coerce")
    if data.empty:
        raise ValueError("Input table is empty")
    if data[["station", "timestamp_utc"]].duplicated().any():
        raise ValueError("Input contains duplicate station/timestamp rows")

    start = data["timestamp_utc"].min()
    end = data["timestamp_utc"].max()
    expected_minutes = int((end - start) / pd.Timedelta(minutes=1)) + 1
    stations = sorted(data["station"].astype(str).unique())
    valid = data[data["value"].notna()]
    valid_counts = valid.groupby("station").size()
    first_valid = valid.groupby("station")["timestamp_utc"].min()
    last_valid = valid.groupby("station")["timestamp_utc"].max()

    station_records: list[dict[str, object]] = []
    for station in stations:
        observed = int(valid_counts.get(station, 0))
        missing = expected_minutes - observed
        station_records.append(
            {
                "station": station,
                "expected_minutes": expected_minutes,
                "observed_minutes": observed,
                "missing_minutes": missing,
                "missing_fraction": missing / expected_minutes,
                "first_valid_timestamp": _timestamp_text(first_valid.get(station, pd.NaT)),
                "last_valid_timestamp": _timestamp_text(last_valid.get(station, pd.NaT)),
            }
        )

    station_summary = pd.DataFrame.from_records(station_records, columns=STATION_COLUMNS)
    total_expected = expected_minutes * len(stations)
    total_missing = int(station_summary["missing_minutes"].sum())
    coverage = pd.DataFrame.from_records(
        [
            {
                "overall_row_count": len(data),
                "station_count": len(stations),
                "start_timestamp_utc": _timestamp_text(start),
                "end_timestamp_utc": _timestamp_text(end),
                "expected_minutes_per_station": expected_minutes,
                "total_missing_observations": total_missing,
                "missing_fraction": total_missing / total_expected,
            }
        ],
        columns=COVERAGE_COLUMNS,
    )
    return coverage, station_summary


def write_coverage_summaries(
    input_path: str | Path, output_dir: str | Path
) -> tuple[Path, Path, pd.DataFrame, pd.DataFrame]:
    frame = load_ingest_table(input_path)
    coverage, stations = calculate_coverage_summaries(frame)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    coverage_path = destination / "coverage_summary.csv"
    station_path = destination / "station_missing_summary.csv"
    coverage.to_csv(coverage_path, index=False)
    stations.to_csv(station_path, index=False)
    return coverage_path, station_path, coverage, stations


def _complete_grid(frame: pd.DataFrame) -> pd.DataFrame:
    timestamps = pd.date_range(
        frame["timestamp_utc"].min(),
        frame["timestamp_utc"].max(),
        freq="1min",
        tz="UTC",
    )
    stations = sorted(frame["station"].astype(str).unique())
    index = pd.MultiIndex.from_product(
        [stations, timestamps], names=["station", "timestamp_utc"]
    )
    return (
        frame.set_index(["station", "timestamp_utc"])[["value"]]
        .reindex(index)
        .reset_index()
    )


def normalized_station_values(frame: pd.DataFrame, baseline_hours: float = 6.0) -> pd.DataFrame:
    if baseline_hours <= 0:
        raise ValueError("baseline_hours must be greater than zero")
    grid = _complete_grid(frame)
    baseline_start = grid["timestamp_utc"].min()
    baseline_end = baseline_start + pd.Timedelta(hours=baseline_hours)
    baseline_rows = grid[
        (grid["timestamp_utc"] >= baseline_start)
        & (grid["timestamp_utc"] < baseline_end)
    ]
    baselines = baseline_rows.groupby("station", observed=True)["value"].median()
    grid["baseline_value"] = grid["station"].map(baselines)
    grid["normalized_percent"] = 100.0 * (grid["value"] / grid["baseline_value"] - 1.0)
    invalid_baseline = grid["baseline_value"].isna() | grid["baseline_value"].eq(0)
    grid.loc[invalid_baseline, "normalized_percent"] = np.nan
    return grid


def _save_all_station_plot(
    normalized: pd.DataFrame,
    output_path: Path,
    baseline_hours: float,
    event_id: str,
) -> None:
    fig, ax = plt.subplots(figsize=(15, 8), constrained_layout=True)
    for station, rows in normalized.groupby("station", sort=True):
        ax.plot(
            rows["timestamp_utc"],
            rows["normalized_percent"],
            linewidth=0.8,
            label=station,
        )
    start = normalized["timestamp_utc"].min()
    ax.axvspan(start, start + pd.Timedelta(hours=baseline_hours), color="#d9d9d9", alpha=0.45)
    ax.axhline(0, color="#333333", linewidth=0.7)
    ax.set(title=f"{event_id} normalized neutron monitor traces", xlabel="UTC", ylabel="Change from baseline median (%)")
    ax.grid(axis="y", color="#dddddd", linewidth=0.5)
    ax.legend(ncol=4, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.1))
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def _save_missingness_heatmap(
    frame: pd.DataFrame, output_path: Path, event_id: str
) -> None:
    grid = _complete_grid(frame)
    matrix = (
        grid.assign(is_missing=grid["value"].isna())
        .pivot(index="station", columns="timestamp_utc", values="is_missing")
        .sort_index()
    )
    fig_height = max(5.0, 0.35 * len(matrix.index) + 2.0)
    fig, ax = plt.subplots(figsize=(15, fig_height), constrained_layout=True)
    image = ax.imshow(
        matrix.to_numpy(dtype=int),
        aspect="auto",
        interpolation="nearest",
        cmap=ListedColormap(["#f2f2f2", "#c43c39"]),
        vmin=0,
        vmax=1,
    )
    ax.set_yticks(np.arange(len(matrix.index)), labels=matrix.index)
    tick_positions = np.linspace(0, max(len(matrix.columns) - 1, 0), num=7, dtype=int)
    tick_positions = np.unique(tick_positions)
    ax.set_xticks(
        tick_positions,
        labels=[matrix.columns[position].strftime("%m-%d\n%H:%M") for position in tick_positions],
    )
    ax.set(title=f"{event_id} station missingness", xlabel="UTC", ylabel="Station")
    colorbar = fig.colorbar(image, ax=ax, ticks=[0, 1], fraction=0.025, pad=0.02)
    colorbar.ax.set_yticklabels(["Observed", "Missing"])
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def _save_station_plots(
    normalized: pd.DataFrame, output_dir: Path, baseline_hours: float
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    start = normalized["timestamp_utc"].min()
    for station, rows in normalized.groupby("station", sort=True):
        output_path = output_dir / f"{station}.png"
        fig, ax = plt.subplots(figsize=(12, 4), constrained_layout=True)
        ax.plot(rows["timestamp_utc"], rows["normalized_percent"], color="#156082", linewidth=0.9)
        ax.axvspan(start, start + pd.Timedelta(hours=baseline_hours), color="#d9d9d9", alpha=0.45)
        ax.axhline(0, color="#333333", linewidth=0.7)
        ax.set(
            title=f"{station} normalized neutron monitor trace",
            xlabel="UTC",
            ylabel="Change from baseline median (%)",
        )
        ax.grid(axis="y", color="#dddddd", linewidth=0.5)
        if rows["normalized_percent"].isna().all():
            ax.text(0.5, 0.5, "No valid baseline-normalized data", ha="center", va="center", transform=ax.transAxes)
        fig.savefig(output_path, dpi=160, bbox_inches="tight")
        plt.close(fig)
        paths.append(output_path)
    return paths


def write_ingest_plots(
    input_path: str | Path,
    output_dir: str | Path,
    baseline_hours: float = 6.0,
    *,
    event_id: str = "GLE77",
) -> list[Path]:
    frame = load_ingest_table(input_path)
    normalized = normalized_station_values(frame, baseline_hours=baseline_hours)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    all_station_path = destination / "normalized_station_traces.png"
    missingness_path = destination / "station_missingness_heatmap.png"
    _save_all_station_plot(normalized, all_station_path, baseline_hours, event_id)
    _save_missingness_heatmap(frame, missingness_path, event_id)
    station_paths = _save_station_plots(
        normalized, destination / "per_station_traces", baseline_hours
    )
    return [all_station_path, missingness_path, *station_paths]


def _manifest_summary(input_path: Path) -> list[str]:
    manifest_path = input_path.with_name("retrieval_manifest.json")
    if not manifest_path.exists():
        return [f"- Manifest: not found at `{manifest_path}`"]
    try:
        entries = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"- Manifest: could not be read ({exc})"]
    statuses = sorted({str(entry.get("status", "unknown")) for entry in entries})
    cached = sum(bool(entry.get("from_cache")) for entry in entries)
    raw_files = {str(entry.get("raw_file")) for entry in entries if entry.get("raw_file")}
    return [
        f"- Manifest: `{manifest_path}`",
        f"- Retrieval chunks: {len(entries)}",
        f"- Status values: {', '.join(statuses)}",
        f"- Cached chunks recorded: {cached}",
        f"- Raw response files referenced: {len(raw_files)}",
    ]


def write_qc_report(
    input_path: str | Path,
    output_dir: str | Path,
    coverage: pd.DataFrame,
    stations: pd.DataFrame,
    *,
    baseline_hours: float | None = None,
    event_id: str = "GLE77",
) -> Path:
    source = Path(input_path)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    report_path = destination / "ingest_qc_report.md"
    overall = coverage.iloc[0]
    high_missing = stations[stations["missing_fraction"] > 0.05]
    plot_note = (
        f"Plots use each station's median in the first {baseline_hours:g} hours as baseline."
        if baseline_hours is not None
        else "Plots have not been generated by this command."
    )
    lines = [
        f"# {event_id} Ingest QC Report",
        "",
        "## Coverage",
        "",
        f"- Source table: `{source}`",
        f"- Rows in source table: {int(overall['overall_row_count'])}",
        f"- Stations: {int(overall['station_count'])}",
        f"- Time span: {overall['start_timestamp_utc']} to {overall['end_timestamp_utc']}",
        f"- Expected minutes per station: {int(overall['expected_minutes_per_station'])}",
        f"- Missing observations: {int(overall['total_missing_observations'])} ({overall['missing_fraction']:.4%})",
        "- Missing values were not interpolated.",
        "",
        "## Retrieval Manifest",
        "",
        *_manifest_summary(source),
        "",
        "## Outputs",
        "",
        "- [Coverage summary](coverage_summary.csv)",
        "- [Station missing summary](station_missing_summary.csv)",
        "- [Normalized station traces](normalized_station_traces.png)",
        "- [Station missingness heatmap](station_missingness_heatmap.png)",
        "- [Per-station traces](per_station_traces/)",
        "",
        plot_note,
        "",
        "## Stations Above 5% Missing",
        "",
    ]
    if high_missing.empty:
        lines.append("None.")
    else:
        lines.extend(
            [
                "| Station | Missing minutes | Missing fraction | First valid | Last valid |",
                "|---|---:|---:|---|---|",
            ]
        )
        for row in high_missing.itertuples(index=False):
            lines.append(
                f"| {row.station} | {row.missing_minutes} | {row.missing_fraction:.2%} | "
                f"{row.first_valid_timestamp or 'N/A'} | {row.last_valid_timestamp or 'N/A'} |"
            )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path


def summarize_ingest(
    input_path: str | Path, output_dir: str | Path, *, event_id: str = "GLE77"
) -> list[Path]:
    coverage_path, station_path, coverage, stations = write_coverage_summaries(
        input_path, output_dir
    )
    report_path = write_qc_report(
        input_path, output_dir, coverage, stations, event_id=event_id
    )
    return [coverage_path, station_path, report_path]


def plot_ingest(
    input_path: str | Path,
    output_dir: str | Path,
    baseline_hours: float = 6.0,
    *,
    event_id: str = "GLE77",
) -> list[Path]:
    coverage_path, station_path, coverage, stations = write_coverage_summaries(
        input_path, output_dir
    )
    plot_paths = write_ingest_plots(
        input_path, output_dir, baseline_hours, event_id=event_id
    )
    report_path = write_qc_report(
        input_path,
        output_dir,
        coverage,
        stations,
        baseline_hours=baseline_hours,
        event_id=event_id,
    )
    return [coverage_path, station_path, *plot_paths, report_path]
