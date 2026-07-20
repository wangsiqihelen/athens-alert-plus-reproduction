from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from .phase1 import build_event_paths, run_phase1_event


COMPARISON_COLUMNS = [
    "event_id",
    "station_set",
    "requested_station_count",
    "retrieved_station_count",
    "usable_station_count",
    "degraded_station_count",
    "excluded_station_count",
    "unavailable_station_count",
    "cleaned_station_alert_count",
    "general_alert_time",
    "triggering_stations",
    "usable_station_alerts_in_window",
    "notes",
]


def run_station_set_comparison(
    event_id: str,
    events_path: str | Path,
    station_config_path: str | Path,
    output_root: str | Path,
    report_root: str | Path,
    *,
    force: bool = False,
) -> tuple[Path, Path, pd.DataFrame]:
    records: list[dict[str, object]] = []
    for station_set in ("debug_16", "alert_plus_table_a2"):
        result = run_phase1_event(
            event_id,
            events_path,
            station_config_path,
            output_root,
            report_root,
            force=force,
            station_set=station_set,
        )
        paths = build_event_paths(
            event_id, output_root, report_root, station_set=station_set
        )
        station_summary = pd.read_csv(
            paths.station_report / "station_alert_summary.csv"
        )
        unavailable_count = int(result.get("unavailable_station_count", 0))
        notes = (
            "Published Table A2 thresholds; unavailable stations reflect NMDB "
            "coverage, not evidence against the published method."
            if station_set == "alert_plus_table_a2"
            else "Current provisional 16-station regression/debug configuration."
        )
        if unavailable_count:
            notes += f" {unavailable_count} station(s) unavailable."
        records.append(
            {
                "event_id": event_id.upper(),
                "station_set": station_set,
                "requested_station_count": int(
                    result.get("requested_station_count", len(station_summary))
                ),
                "retrieved_station_count": int(
                    result.get("retrieved_station_count", len(station_summary))
                ),
                "usable_station_count": int(
                    result.get(
                        "usable_station_count",
                        station_summary["quality_status"].eq("usable").sum(),
                    )
                ),
                "degraded_station_count": int(
                    result.get(
                        "degraded_station_count",
                        station_summary["quality_status"].eq("degraded").sum(),
                    )
                ),
                "excluded_station_count": int(
                    result.get(
                        "excluded_station_count",
                        station_summary["quality_status"].eq("exclude").sum(),
                    )
                ),
                "unavailable_station_count": unavailable_count,
                "cleaned_station_alert_count": int(
                    station_summary["cleaned_alert_events"].sum()
                ),
                "general_alert_time": result.get("general_alert_time", ""),
                "triggering_stations": result.get("triggering_stations", "[]"),
                "usable_station_alerts_in_window": int(
                    result.get("usable_station_alerts_in_window", 0)
                ),
                "notes": notes,
            }
        )
    frame = pd.DataFrame.from_records(records, columns=COMPARISON_COLUMNS)
    destination = Path(report_root) / f"{event_id.lower()}_station_set_comparison_v0"
    destination.mkdir(parents=True, exist_ok=True)
    csv_path = destination / "station_set_comparison.csv"
    report_path = destination / "station_set_comparison.md"
    frame.to_csv(csv_path, index=False)
    lines = [
        f"# {event_id.upper()} Station-Set Comparison",
        "",
        "The debug regression set and strict published Table A2 set use the same station and network algorithms. Only station membership and configured station-dependent thresholds differ.",
        "",
        "| Station set | Requested | Retrieved | Usable | Degraded | Excluded | Unavailable | Cleaned alerts | General Alert time | Triggering stations | Usable alerts in window |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|",
    ]
    for row in frame.itertuples(index=False):
        stations = ", ".join(json.loads(row.triggering_stations)) or "None"
        lines.append(
            f"| {row.station_set} | {row.requested_station_count} | "
            f"{row.retrieved_station_count} | {row.usable_station_count} | "
            f"{row.degraded_station_count} | {row.excluded_station_count} | "
            f"{row.unavailable_station_count} | {row.cleaned_station_alert_count} | "
            f"{row.general_alert_time or 'None'} | {stations} | "
            f"{row.usable_station_alerts_in_window} |"
        )
    lines.extend(["", "## Notes", ""])
    for row in frame.itertuples(index=False):
        lines.append(f"- **{row.station_set}:** {row.notes}")
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return csv_path, report_path, frame
