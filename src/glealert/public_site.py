from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from .alert_plus_config import (
    AlertPlusConfig,
    AlertPlusEvent,
    load_alert_plus_config,
    load_alert_plus_events,
)


SUMMARY_COLUMNS = [
    "event_id", "validation_group", "expected_detection",
    "official_onset_utc", "published_alert_utc",
    "historical_ori_alert_utc", "historical_ori_outcome",
    "historical_ori_offset_minutes", "historical_ori_available_stations",
    "historical_ori_coverage", "offline_revori_alert_utc",
    "offline_revori_outcome", "offline_revori_offset_minutes",
    "offline_revori_available_stations", "offline_revori_coverage",
]

def _hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _iso(value: object | None) -> str:
    return "" if value is None or pd.isna(value) else pd.Timestamp(value).isoformat()


def _find_run(root: Path, event_id: str, mode: str, config: AlertPlusConfig) -> Path:
    matches: list[tuple[str, Path]] = []
    base = root / event_id.lower() / mode / "canonical"
    for path in base.glob("*/run_manifest.json"):
        manifest = json.loads(path.read_text(encoding="utf-8"))
        configured = (manifest.get("configuration") or {}).get("config_sha256")
        if manifest.get("status") == "complete" and configured == config.config_sha256:
            matches.append((str(manifest.get("completed_at_utc", "")), path.parent))
    if not matches:
        raise FileNotFoundError(
            f"No complete {mode} run for {event_id} matches {config.config_sha256[:8]}"
        )
    return sorted(matches)[-1][1]


def _result(run: Path, event: AlertPlusEvent) -> dict[str, object]:
    station = pd.read_parquet(run / "station_states.parquet")
    network = pd.read_parquet(run / "network_states.parquet")
    station["timestamp_utc"] = pd.to_datetime(station["timestamp_utc"], utc=True)
    network["timestamp_utc"] = pd.to_datetime(network["timestamp_utc"], utc=True)
    sw = station[station["timestamp_utc"].between(
        event.evaluation_start_utc, event.evaluation_end_utc, inclusive="both"
    )]
    nw = network[network["timestamp_utc"].between(
        event.evaluation_start_utc, event.evaluation_end_utc, inclusive="both"
    )]
    starts = nw[nw["general_alert_started"]]
    alert = None if starts.empty else pd.Timestamp(starts.iloc[0]["timestamp_utc"])
    reference = event.official_onset_utc or event.published_general_alert_utc
    offset = None if alert is None or reference is None else float(
        (alert - pd.Timestamp(reference)) / pd.Timedelta(minutes=1)
    )
    valid = sw[sw["canonical_value_valid"].fillna(False)]
    minutes = int(
        (pd.Timestamp(event.evaluation_end_utc) - pd.Timestamp(event.evaluation_start_utc))
        / pd.Timedelta(minutes=1)
    ) + 1
    if event.validation_group == "post_publication_validation":
        outcome = "TP" if alert is not None else "FN"
    elif event.expected_detection:
        outcome = "REPRODUCED" if alert is not None else "MISSED"
    else:
        outcome = "EXPECTED_MISS" if alert is None else "UNEXPECTED_ALERT"
    triggering = [] if starts.empty else json.loads(str(starts.iloc[0]["triggering_stations"]))
    return {
        "run": run, "station": station, "network": network, "sw": sw, "nw": nw,
        "alert": alert, "offset": offset, "outcome": outcome,
        "available": int(valid["station"].nunique()),
        "coverage": float(len(valid) / (40 * minutes)) if minutes else 0.0,
        "triggering": triggering,
        "manifest": json.loads((run / "run_manifest.json").read_text(encoding="utf-8")),
    }


def _markers(ax: object, event: AlertPlusEvent, result: dict[str, object]) -> None:
    if event.official_onset_utc:
        ax.axvline(pd.Timestamp(event.official_onset_utc), color="#2a9d8f", linestyle=":", label="Official onset")
    if event.published_general_alert_utc:
        ax.axvline(pd.Timestamp(event.published_general_alert_utc), color="#457b9d", linestyle="--", label="Published Alert+")
    if result["alert"] is not None:
        ax.axvline(pd.Timestamp(result["alert"]), color="#d62828", linewidth=1.7, label="Replicated alert")


def _station_metrics(rows: pd.DataFrame) -> dict[str, object]:
    """Summarize one station within an event evaluation window."""
    total_minutes = len(rows)
    valid = rows["canonical_value_valid"].fillna(False).astype(bool)
    baseline_ready = valid & rows["threshold"].notna()
    starts = rows.loc[
        rows["station_alert_started"].fillna(False).astype(bool), "timestamp_utc"
    ].sort_values()
    runs = pd.to_numeric(rows["consecutive_exceedances"], errors="coerce").fillna(0)
    max_run = int(runs.max()) if not runs.empty else 0
    if int(valid.sum()) == 0:
        status = "Unavailable"
    elif not starts.empty:
        status = "Alert"
    elif max_run >= 2:
        status = "Warning"
    elif max_run >= 1:
        status = "Watch"
    else:
        status = "Quiet"
    sigma_values = pd.to_numeric(rows["n_sigma"], errors="coerce").dropna()
    excess_values = pd.to_numeric(rows["excess"], errors="coerce").dropna()
    return {
        "status": status,
        "n_sigma": None if sigma_values.empty else float(sigma_values.iloc[0]),
        "total_minutes": total_minutes,
        "valid_minutes": int(valid.sum()),
        "measurement_coverage": (
            float(valid.mean()) if total_minutes else 0.0
        ),
        "baseline_ready_minutes": int(baseline_ready.sum()),
        "baseline_ready_coverage": (
            float(baseline_ready.mean()) if total_minutes else 0.0
        ),
        "max_run": max_run,
        "alert_start_count": len(starts),
        "first_alert": None if starts.empty else pd.Timestamp(starts.iloc[0]),
        "alert_starts": [pd.Timestamp(value) for value in starts],
        "max_excess": None if excess_values.empty else float(excess_values.max()),
    }


def _station_overview(
    ori: dict[str, object], revised: dict[str, object]
) -> pd.DataFrame:
    stations = sorted(
        set(ori["sw"]["station"].astype(str))
        | set(revised["sw"]["station"].astype(str))
    )
    records: list[dict[str, object]] = []
    for station in stations:
        ori_metrics = _station_metrics(ori["sw"][ori["sw"]["station"].eq(station)])
        revised_metrics = _station_metrics(
            revised["sw"][revised["sw"]["station"].eq(station)]
        )
        record: dict[str, object] = {"station": station}
        record.update({f"historical_ori_{key}": value for key, value in ori_metrics.items()})
        record.update({f"offline_revori_{key}": value for key, value in revised_metrics.items()})
        records.append(record)
    return pd.DataFrame.from_records(records)


def _number(value: object, digits: int = 2) -> str:
    if value is None or pd.isna(value):
        return "N/A"
    return f"{float(value):.{digits}f}"


def _clock(value: object | None) -> str:
    return "—" if value is None or pd.isna(value) else pd.Timestamp(value).strftime("%H:%M")


def _station_plot(
    station: str,
    event: AlertPlusEvent,
    ori: dict[str, object],
    revised: dict[str, object],
    output: Path,
) -> None:
    fig, axes = plt.subplots(2, 1, figsize=(11, 7.2), sharex=True)
    for ax, mode, result in zip(
        axes,
        ("historical_ori (primary)", "offline_revori (sensitivity)"),
        (ori, revised),
        strict=True,
    ):
        rows = result["sw"][result["sw"]["station"].eq(station)].copy()
        rows = rows.sort_values("timestamp_utc")
        if rows.empty or rows["canonical_value_valid"].fillna(False).sum() == 0:
            ax.text(
                .5, .5, "No valid measurements in the evaluation window",
                ha="center", va="center", transform=ax.transAxes,
            )
        else:
            ax.plot(
                rows["timestamp_utc"], rows["value"], color="#264653",
                linewidth=1.15, label="Measurement",
            )
            ax.plot(
                rows["timestamp_utc"], rows["baseline_mean"], color="#457b9d",
                linewidth=.9, alpha=.8, label="Baseline mean",
            )
            ax.plot(
                rows["timestamp_utc"], rows["threshold"], color="#e76f51",
                linewidth=1.1, label="Threshold",
            )
            exceeds = rows["exceeds_threshold"].fillna(False).astype(bool)
            ax.scatter(
                rows.loc[exceeds, "timestamp_utc"], rows.loc[exceeds, "value"],
                color="#f4a261", edgecolor="#9c531b", linewidth=.35, s=22,
                zorder=4, label="Strict exceedance",
            )
            starts = rows["station_alert_started"].fillna(False).astype(bool)
            ax.scatter(
                rows.loc[starts, "timestamp_utc"], rows.loc[starts, "value"],
                color="#d62828", marker="^", s=58, zorder=5,
                label="Station Alert start",
            )
            active = rows["station_alert_active"].fillna(False).astype(bool)
            ax.fill_between(
                rows["timestamp_utc"], 0, 1, where=active,
                transform=ax.get_xaxis_transform(), step="post",
                color="#d62828", alpha=.07, label="15-min Alert hold",
            )
        _markers(ax, event, result)
        ax.set_ylabel("Count rate")
        ax.set_title(mode, loc="left", fontsize=10)
        ax.grid(alpha=.2)
        handles, labels = ax.get_legend_handles_labels()
        unique = dict(zip(labels, handles))
        if unique:
            ax.legend(unique.values(), unique.keys(), fontsize=7, ncol=4, loc="best")
    axes[-1].set_xlim(
        pd.Timestamp(event.evaluation_start_utc), pd.Timestamp(event.evaluation_end_utc)
    )
    axes[-1].xaxis.set_major_formatter(
        mdates.DateFormatter("%H:%M", tz=event.evaluation_start_utc.tzinfo)
    )
    axes[-1].set_xlabel(
        f"UTC on {pd.Timestamp(event.evaluation_start_utc).strftime('%Y-%m-%d')}"
    )
    fig.suptitle(f"{event.event_id} · {station}: measurement, baseline and threshold")
    fig.tight_layout()
    fig.savefig(output, dpi=150, metadata={"Software": "gle-alert-replica"})
    plt.close(fig)


def _interesting_minutes(rows: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    usable = rows[
        rows["canonical_value_valid"].fillna(False).astype(bool)
        & rows["threshold"].notna()
    ].copy()
    if usable.empty:
        return usable
    usable["_run"] = pd.to_numeric(
        usable["consecutive_exceedances"], errors="coerce"
    ).fillna(0)
    usable["_excess"] = pd.to_numeric(usable["excess"], errors="coerce")
    interesting = usable[
        usable["exceeds_threshold"].fillna(False).astype(bool)
        | usable["station_alert_started"].fillna(False).astype(bool)
    ]
    pool = interesting if not interesting.empty else usable
    selected = pool.sort_values(
        ["_run", "_excess", "timestamp_utc"], ascending=[False, False, True]
    ).head(limit)
    return selected.sort_values("timestamp_utc")


def _station_detail_page(
    station: str,
    event: AlertPlusEvent,
    ori: dict[str, object],
    revised: dict[str, object],
) -> str:
    ori_rows = ori["sw"][ori["sw"]["station"].eq(station)]
    revised_rows = revised["sw"][revised["sw"]["station"].eq(station)]
    ori_metrics = _station_metrics(ori_rows)
    revised_metrics = _station_metrics(revised_rows)
    expected = event.expected_station_alerts.get(station)
    lines = [
        f"# {event.event_id} · {station}", "",
        f"[← Back to the {event.event_id} 40-station overview](index.md)",
        "", "## Station result", "",
        "| Field | historical_ori (primary) | offline_revori (sensitivity) |",
        "|---|---:|---:|",
        f"| Highest state | **{ori_metrics['status']}** | **{revised_metrics['status']}** |",
        f"| Measurement coverage | {ori_metrics['measurement_coverage']:.1%} | {revised_metrics['measurement_coverage']:.1%} |",
        f"| Complete-baseline coverage | {ori_metrics['baseline_ready_coverage']:.1%} | {revised_metrics['baseline_ready_coverage']:.1%} |",
        f"| Maximum consecutive exceedances | {ori_metrics['max_run']} | {revised_metrics['max_run']} |",
        f"| First Station Alert | {_iso(ori_metrics['first_alert']) or 'None'} | {_iso(revised_metrics['first_alert']) or 'None'} |",
        f"| Station Alert starts | {ori_metrics['alert_start_count']} | {revised_metrics['alert_start_count']} |",
        f"| Maximum excess above threshold | {_number(ori_metrics['max_excess'])} | {_number(revised_metrics['max_excess'])} |",
        "", "## Athens comparison", "",
        f"- Station-specific `n_sigma`: `{_number(ori_metrics['n_sigma'], 1)}`.",
        f"- Published Athens Station Alert time: `{_iso(expected) or 'not listed for this station'}`.",
        f"- Official GLE onset: `{_iso(event.official_onset_utc)}`.",
        f"- Published Athens General Alert: `{_iso(event.published_general_alert_utc) or 'not available'}`.",
        "", "## Time-series evidence", "",
        f"![{event.event_id} {station} station evidence](../../../assets/{event.event_id.lower()}/stations/{station.lower()}.png)",
        "",
        "The shaded interval is the fixed 15-minute Station Alert hold. Gaps are",
        "missing data and are not interpolated. See the [measurement and baseline-point",
        "definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).",
        "", "## Most relevant historical_ori minutes", "",
    ]
    evidence = _interesting_minutes(ori_rows)
    if evidence.empty:
        lines.append("No minute has both a valid measurement and a complete canonical baseline.")
    else:
        lines.extend([
            "The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.",
            "", "| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ])
        for row in evidence.itertuples(index=False):
            lines.append(
                f"| {_iso(row.timestamp_utc)} | {_number(row.value)} | "
                f"{_number(row.baseline_mean)} | {_number(row.baseline_std)} | "
                f"{_number(row.threshold)} | {_number(row.excess)} | "
                f"{int(row.consecutive_exceedances)} | "
                f"{'Yes' if row.station_alert_started else 'No'} |"
            )
    lines.extend([
        "", "## Interpretation", "",
        "- `Unavailable` means no valid current measurement in this evaluation window.",
        "- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.",
        "- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.",
        "- Full NMDB source archives are not redistributed on this website.", "",
    ])
    return "\n".join(lines)


def _station_overview_page(
    event: AlertPlusEvent, station_overview: pd.DataFrame
) -> str:
    slug = event.event_id.lower()
    lines = [
        f"# {event.event_id} · All 40 neutron-monitor stations", "",
        f"[← Back to {event.event_id}](../../{slug}.md)", "",
        "`historical_ori` is the primary result. Open a station to inspect its",
        "measurement, baseline mean, threshold, exceedances, Alert hold and the",
        "`offline_revori` sensitivity comparison.", "",
        "Station state is the maximum station-level run in the evaluation window:",
        "Watch means one strict threshold exceedance, Warning means two consecutive",
        "strict exceedances, and Alert means three or more consecutive strict",
        "exceedances followed by the fixed 15-minute Station Alert hold.", "",
        "| Station | Athens Station Alert | n_sigma | ori state | ori max run | ori first Alert | revori state |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in station_overview.itertuples(index=False):
        expected = event.expected_station_alerts.get(row.station)
        lines.append(
            f"| [{row.station}]({row.station.lower()}.md) | "
            f"{_clock(expected)} | "
            f"{_number(row.historical_ori_n_sigma, 1)} | "
            f"**{row.historical_ori_status}** | {row.historical_ori_max_run} | "
            f"{_clock(row.historical_ori_first_alert)} | "
            f"{row.offline_revori_status} |"
        )
    lines.extend([
        "", f"[Download the derived 40-station summary](../../../data/{slug}_station_summary.csv).", "",
    ])
    return "\n".join(lines)


def _plots(result: dict[str, object], event: AlertPlusEvent, output: Path) -> list[str]:
    sw = result["sw"]
    nw = result["nw"]
    starts = sw[sw["station_alert_started"]].copy()
    fig, ax = plt.subplots(figsize=(10, 3.8))
    if starts.empty:
        ax.text(.5, .5, "No Station Alert starts", ha="center", va="center", transform=ax.transAxes)
        ax.set_yticks([])
    else:
        names = sorted(starts["station"].astype(str).unique())
        positions = {name: index for index, name in enumerate(names)}
        ax.scatter(starts["timestamp_utc"], starts["station"].map(positions), color="#e76f51", s=40)
        ax.set_yticks(list(positions.values()), labels=names)
    _markers(ax, event, result)
    ax.set_xlim(pd.Timestamp(event.evaluation_start_utc), pd.Timestamp(event.evaluation_end_utc))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=event.evaluation_start_utc.tzinfo))
    ax.set(title=f"{event.event_id}: Station Alert starts", xlabel="UTC")
    if ax.get_legend_handles_labels()[0]:
        ax.legend(fontsize=8)
    ax.grid(axis="x", alpha=.25)
    fig.tight_layout()
    fig.savefig(output / "station_alerts.png", dpi=150, metadata={"Software": "gle-alert-replica"})
    plt.close(fig)

    count = "eligible_station_alert_count" if "eligible_station_alert_count" in nw else "active_alert_station_count"
    fig, ax = plt.subplots(figsize=(10, 3.2))
    ax.step(nw["timestamp_utc"], nw[count], where="post", color="#264653")
    ax.axhline(3, color="#e76f51", linestyle="--", label="General Alert threshold")
    _markers(ax, event, result)
    ax.set_xlim(pd.Timestamp(event.evaluation_start_utc), pd.Timestamp(event.evaluation_end_utc))
    ax.set_ylim(bottom=0)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=event.evaluation_start_utc.tzinfo))
    ax.set(title=f"{event.event_id}: Network state", xlabel="UTC", ylabel="Stations in 15-min window")
    ax.legend(fontsize=8)
    ax.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(output / "network_state.png", dpi=150, metadata={"Software": "gle-alert-replica"})
    plt.close(fig)

    selected: list[str] = list(result["triggering"])
    station_starts = sw[sw["station_alert_started"]].sort_values(
        ["timestamp_utc", "station"]
    )
    selected.extend(
        code
        for code in station_starts["station"].astype(str)
        if code not in selected
    )
    selected.extend(code for code in event.expected_station_alerts if code not in selected)
    ranking = sw.groupby("station", observed=True).agg(
        max_run=("consecutive_exceedances", "max"), max_excess=("excess", "max")
    ).reset_index().sort_values(["max_run", "max_excess", "station"], ascending=[False, False, True])
    for code in ranking["station"].astype(str):
        if code not in selected:
            selected.append(code)
        if len(selected) >= 5:
            break
    selected = selected[:5]
    evidence = sw[sw["station"].isin(selected)].copy()
    fig, axes = plt.subplots(len(selected), 1, figsize=(10, 2.15 * len(selected)), sharex=True)
    axes = [axes] if len(selected) == 1 else list(axes)
    for ax, code in zip(axes, selected, strict=True):
        rows = evidence[evidence["station"].eq(code)]
        ax.plot(rows["timestamp_utc"], rows["value"], color="#264653", linewidth=1, label="Value")
        ax.plot(rows["timestamp_utc"], rows["threshold"], color="#e76f51", linewidth=1, label="Threshold")
        alerts = rows[rows["station_alert_started"]]
        ax.scatter(alerts["timestamp_utc"], alerts["value"], color="#d62828", s=24, label="Station Alert")
        ax.set_ylabel(code)
        ax.grid(alpha=.2)
    axes[0].legend(fontsize=8, ncol=3)
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=event.evaluation_start_utc.tzinfo))
    axes[-1].set_xlabel("UTC")
    fig.suptitle(f"{event.event_id}: Selected station evidence", y=1.002)
    fig.tight_layout()
    fig.savefig(output / "threshold_evidence.png", dpi=150, metadata={"Software": "gle-alert-replica"})
    plt.close(fig)
    columns = [
        "station", "timestamp_utc", "value", "baseline_mean", "baseline_std", "n_sigma",
        "threshold", "excess", "exceeds_threshold", "consecutive_exceedances",
        "station_level", "station_alert_started",
    ]
    evidence.loc[:, columns].to_csv(output.parent.parent / "data" / f"{event.event_id.lower()}_evidence.csv", index=False)
    return selected


def _event_page(
    event: AlertPlusEvent,
    ori: dict[str, object],
    revised: dict[str, object],
    selected: list[str],
) -> str:
    slug = event.event_id.lower()
    status = (
        "Parameter-development event; this is a reproduction check, not independent validation."
        if event.validation_group == "development_reproduction"
        else "Post-publication positive case evaluated with frozen 2014 parameters."
    )
    count_col = "eligible_station_alert_count" if "eligible_station_alert_count" in ori["nw"] else "active_alert_station_count"
    max_count = int(ori["nw"][count_col].max())
    valid_stations = set(ori["sw"].loc[ori["sw"]["canonical_value_valid"].fillna(False), "station"].astype(str))
    unavailable = sorted(set(ori["station"]["station"].astype(str)) - valid_stations)
    manifest = ori["manifest"]
    lines = [
        f"# {event.event_id}", "", f"> {status}", "", "## Result", "",
        "| Field | historical_ori (primary) | offline_revori (sensitivity) |",
        "|---|---:|---:|",
        f"| Outcome | **{ori['outcome']}** | **{revised['outcome']}** |",
        f"| General Alert | {_iso(ori['alert']) or 'None'} | {_iso(revised['alert']) or 'None'} |",
        f"| Offset from reference | {ori['offset'] if ori['offset'] is not None else 'N/A'} min | {revised['offset'] if revised['offset'] is not None else 'N/A'} min |",
        f"| Available stations | {ori['available']}/40 | {revised['available']}/40 |",
        f"| Station-minute coverage | {float(ori['coverage']):.1%} | {float(revised['coverage']):.1%} |",
        "", "## Event definition", "",
        f"- Official onset: `{_iso(event.official_onset_utc) or 'not used'}`",
        f"- Published Alert+ time: `{_iso(event.published_general_alert_utc) or 'not available'}`",
        f"- Evaluation window: `{_iso(event.evaluation_start_utc)}` to `{_iso(event.evaluation_end_utc)}` (inclusive)",
        f"- Catalog note: {event.notes or 'None'}", "", "## Evidence", "",
        f"![Station Alert timeline](../assets/{slug}/station_alerts.png)", "",
        f"![Network state](../assets/{slug}/network_state.png)", "",
        f"![Threshold evidence](../assets/{slug}/threshold_evidence.png)", "",
        f"Selected stations: `{', '.join(selected)}`. [Compact evidence CSV](../data/{slug}_evidence.csv). [See all stations]({slug}/stations/index.md).",
    ]
    lines.extend([
        "", "## Interpretation", "",
        f"- Maximum stations in the 15-minute General Alert window: `{max_count}`.",
        f"- Triggering stations: `{', '.join(ori['triggering']) or 'none'}`.",
        f"- Completely unavailable stations: `{', '.join(unavailable) or 'none'}`.",
    ])
    if ori["outcome"] in {"FN", "MISSED"}:
        top = pd.read_csv(Path(ori["run"]) / "near_miss_stations.csv").head(8)
        lines.extend(["- The failure is retained rather than tuned away.", "", "| Station | Max consecutive | Valid minutes | Alert starts |", "|---|---:|---:|---:|"])
        for row in top.itertuples(index=False):
            lines.append(f"| {row.station} | {int(row.maximum_consecutive_exceedances)} | {int(row.valid_minutes)} | {int(row.station_alert_starts)} |")
    lines.extend([
        "", "## Reproducibility", "",
        f"- Config hash: `{manifest['configuration']['config_sha256']}`",
        f"- historical_ori run: `{manifest['run_id']}`",
        f"- offline_revori run: `{revised['manifest']['run_id']}`",
        "- Time basis: NMDB station timestamps, not Athens server timestamps.",
        "- Full NMDB count archives are not published in this repository.",
    ])
    return "\n".join(lines) + "\n"


def _group_page(summary: pd.DataFrame, group: str) -> str:
    rows = summary[summary["validation_group"].eq(group)]
    title = "GLE59–GLE71: Development-Period Reproduction" if group == "development_reproduction" else "GLE72–GLE77: Post-Publication Validation"
    intro = "These events developed the published parameters and do not measure independent predictive performance." if group == "development_reproduction" else "Every event is a positive case. historical_ori is primary and offline_revori is a sensitivity comparison."
    lines = [f"# {title}", "", intro, "", "| Event | Primary outcome | Primary alert | Revised-data outcome |", "|---|---:|---:|---:|"]
    for row in rows.itertuples(index=False):
        lines.append(f"| [{row.event_id}](events/{row.event_id.lower()}.md) | {row.historical_ori_outcome} | {row.historical_ori_alert_utc or 'None'} | {row.offline_revori_outcome} |")
    return "\n".join(lines) + "\n"


def _aggregate(
    summary: pd.DataFrame, quiet_metrics: dict[str, object] | None = None
) -> str:
    dev = summary[summary["validation_group"].eq("development_reproduction")]
    post = summary[summary["validation_group"].eq("post_publication_validation")]
    reproduced = int(dev["historical_ori_outcome"].eq("REPRODUCED").sum())
    expected_miss = int(dev["historical_ori_outcome"].eq("EXPECTED_MISS").sum())
    tp = int(post["historical_ori_outcome"].eq("TP").sum())
    fn = int(post["historical_ori_outcome"].eq("FN").sum())
    recall = tp / (tp + fn) if tp + fn else float("nan")
    lines = [
        "# Aggregate Results", "", "## Development-period reproduction", "",
        f"- Expected detections reproduced: **{reproduced}/12**",
        f"- Published expected miss reproduced: **{expected_miss}/1**",
        "- This is not an independent confusion matrix.", "",
        "## Post-publication event validation", "", f"- TP: **{tp}**", f"- FN: **{fn}**",
        f"- Event recall: **{recall:.1%}**", "- TN is intentionally not defined.",
        "- Precision and F1 are not pooled across the event sample and a single quiet-year pilot.", "",
    ]
    if quiet_metrics is None:
        lines.extend([
            "!!! warning \"False-positive rate not yet established\"",
            "    Event-window runs cannot measure false alerts. No claim of zero false positives is made.", "",
        ])
    else:
        lines.extend([
            "## 2019 quiet-year pilot", "",
            f"- Raw FP starts: **{quiet_metrics['raw_fp_count']}**",
            f"- Operational FP episodes: **{quiet_metrics['operational_fp_episode_count']}**",
            f"- Available stations: **{quiet_metrics.get('available_station_count', 'N/A')}/40**",
            f"- Station-minute coverage: **{float(quiet_metrics.get('station_minute_coverage', 0)):.1%}**",
            "- No GLE truth event intersects 2019, so TP/FN are not defined for this scan.",
            "- This result is a one-year pilot, not the final 2013–2025 false-alert estimate.", "",
        ])
    lines.extend(["[Download the event summary](data/event_summary.csv).", ""])
    return "\n".join(lines)


def build_public_site(
    config_path: str | Path,
    results_root: str | Path,
    output_dir: str | Path = "docs/generated",
    quiet_metrics_path: str | Path | None = None,
) -> Path:
    config = load_alert_plus_config(config_path)
    events = load_alert_plus_events(config.event_catalog)
    destination = Path(output_dir)
    if destination.exists():
        shutil.rmtree(destination)
    for subdir in ("events", "assets", "data"):
        (destination / subdir).mkdir(parents=True)
    records: list[dict[str, object]] = []
    runs: dict[str, dict[str, str]] = {}
    for event_id, event in sorted(events.items(), key=lambda item: int(item[0][3:])):
        ori = _result(_find_run(Path(results_root), event_id, "historical_ori", config), event)
        revised = _result(_find_run(Path(results_root), event_id, "offline_revori", config), event)
        asset_dir = destination / "assets" / event_id.lower()
        asset_dir.mkdir()
        selected = _plots(ori, event, asset_dir)
        slug = event_id.lower()
        overview = _station_overview(ori, revised)
        if len(overview) != 40:
            raise ValueError(
                f"{event_id} station overview has {len(overview)} rows, expected 40"
            )
        station_page_dir = destination / "events" / slug / "stations"
        station_asset_dir = asset_dir / "stations"
        station_page_dir.mkdir(parents=True)
        station_asset_dir.mkdir(parents=True)
        for station in overview["station"].astype(str):
            _station_plot(
                station, event, ori, revised,
                station_asset_dir / f"{station.lower()}.png",
            )
            (station_page_dir / f"{station.lower()}.md").write_text(
                _station_detail_page(station, event, ori, revised), encoding="utf-8"
            )
        (station_page_dir / "index.md").write_text(
            _station_overview_page(event, overview), encoding="utf-8"
        )
        export = overview.drop(
            columns=[
                "historical_ori_alert_starts",
                "offline_revori_alert_starts",
            ]
        ).copy()
        for column in (
            "historical_ori_first_alert", "offline_revori_first_alert"
        ):
            export[column] = export[column].map(_iso)
        export.to_csv(
            destination / "data" / f"{slug}_station_summary.csv", index=False
        )
        (destination / "events" / f"{event_id.lower()}.md").write_text(
            _event_page(event, ori, revised, selected), encoding="utf-8"
        )
        records.append({
            "event_id": event_id, "validation_group": event.validation_group,
            "expected_detection": event.expected_detection,
            "official_onset_utc": _iso(event.official_onset_utc),
            "published_alert_utc": _iso(event.published_general_alert_utc),
            "historical_ori_alert_utc": _iso(ori["alert"]),
            "historical_ori_outcome": ori["outcome"],
            "historical_ori_offset_minutes": ori["offset"],
            "historical_ori_available_stations": ori["available"],
            "historical_ori_coverage": ori["coverage"],
            "offline_revori_alert_utc": _iso(revised["alert"]),
            "offline_revori_outcome": revised["outcome"],
            "offline_revori_offset_minutes": revised["offset"],
            "offline_revori_available_stations": revised["available"],
            "offline_revori_coverage": revised["coverage"],
        })
        runs[event_id] = {"historical_ori": ori["manifest"]["run_id"], "offline_revori": revised["manifest"]["run_id"]}
    summary = pd.DataFrame.from_records(records, columns=SUMMARY_COLUMNS)
    summary.to_csv(destination / "data" / "event_summary.csv", index=False)
    (destination / "development.md").write_text(_group_page(summary, "development_reproduction"), encoding="utf-8")
    (destination / "post_publication.md").write_text(_group_page(summary, "post_publication_validation"), encoding="utf-8")
    quiet_metrics = (
        None
        if quiet_metrics_path is None
        else json.loads(Path(quiet_metrics_path).read_text(encoding="utf-8"))
    )
    (destination / "aggregate.md").write_text(
        _aggregate(summary, quiet_metrics), encoding="utf-8"
    )
    output_hashes = {str(path.relative_to(destination)): _hash(path) for path in sorted(destination.rglob("*")) if path.is_file()}
    manifest = destination / "public_site_manifest.json"
    manifest.write_text(json.dumps({
        "status": "complete", "config_sha256": config.config_sha256,
        "event_catalog_sha256": _hash(config.event_catalog), "event_count": len(summary),
        "runs": runs,
        "quiet_metrics_sha256": (
            None if quiet_metrics_path is None else _hash(Path(quiet_metrics_path))
        ),
        "output_sha256": output_hashes,
    }, indent=2) + "\n", encoding="utf-8")
    return manifest
