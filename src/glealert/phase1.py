from __future__ import annotations

import json
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

import pandas as pd
import yaml

from .config import EventConfig, RunConfig, load_config
from .ingest import download_event
from .network_alerts import run_network_alerts
from .nondetection import generate_nondetection_diagnostics
from .reporting import plot_ingest
from .station_alerts import (
    load_station_alert_config,
    resolve_station_set,
    run_station_alerts,
)


PHASE1_SUMMARY_COLUMNS = [
    "event_id",
    "start_utc",
    "end_utc",
    "ingest_status",
    "station_alert_status",
    "network_alert_status",
    "detection_status",
    "general_alert_time",
    "triggering_stations",
    "triggering_station_times",
    "usable_station_alerts_in_window",
    "excluded_stations",
    "degraded_stations",
    "notes",
    "error_message",
]


@dataclass(frozen=True)
class Phase1Event:
    event_id: str
    start_utc: datetime
    end_utc: datetime
    notes: str


@dataclass(frozen=True)
class Phase1EventCatalog:
    path: Path
    ingest_template: Path
    events: dict[str, Phase1Event]
    network_mode: str
    network_cooldown_minutes: int


@dataclass(frozen=True)
class Phase1EventPaths:
    event_slug: str
    ingest_data: Path
    station_data: Path
    ingest_report: Path
    station_report: Path
    network_report: Path


def _utc_datetime(value: object) -> datetime:
    if isinstance(value, datetime):
        parsed = value
    else:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError(f"Timestamp must include a UTC offset: {value}")
    return parsed.astimezone(timezone.utc)


def _resolve_catalog_path(catalog_path: Path, value: str | Path) -> Path:
    candidate = Path(value)
    if candidate.is_absolute():
        return candidate
    beside_catalog = catalog_path.parent / candidate
    return beside_catalog if beside_catalog.exists() else candidate


def load_event_catalog(path: str | Path) -> Phase1EventCatalog:
    catalog_path = Path(path)
    payload = yaml.safe_load(catalog_path.read_text(encoding="utf-8")) or {}
    event_payload = payload.get("events")
    if not isinstance(event_payload, dict) or not event_payload:
        raise ValueError("Event catalog must contain a non-empty events mapping")
    events: dict[str, Phase1Event] = {}
    for raw_event_id, settings in event_payload.items():
        if not isinstance(settings, dict):
            raise ValueError(f"Event {raw_event_id} settings must be a mapping")
        event_id = str(raw_event_id).upper()
        start = _utc_datetime(settings["start_utc"])
        end = _utc_datetime(settings["end_utc"])
        if start >= end:
            raise ValueError(f"Event {event_id} start must be earlier than end")
        events[event_id] = Phase1Event(
            event_id=event_id,
            start_utc=start,
            end_utc=end,
            notes=str(settings.get("notes", "")),
        )
    template_value = payload.get("ingest_template", "run_gle77_revori.yaml")
    network_rule = payload.get("network_rule") or {}
    network_mode = str(network_rule.get("mode", "single_event"))
    if network_mode not in {"single_event", "continuous_benchmark"}:
        raise ValueError("Invalid Phase 1 network mode")
    network_cooldown_minutes = int(
        network_rule.get("cooldown_minutes", 360)
    )
    if network_cooldown_minutes < 0:
        raise ValueError("Network cooldown must not be negative")
    return Phase1EventCatalog(
        path=catalog_path,
        ingest_template=_resolve_catalog_path(catalog_path, template_value),
        events=events,
        network_mode=network_mode,
        network_cooldown_minutes=network_cooldown_minutes,
    )


def build_event_paths(
    event_id: str,
    output_root: str | Path,
    report_root: str | Path,
    station_set: str | None = None,
) -> Phase1EventPaths:
    slug = event_id.lower()
    path_slug = slug if station_set is None else f"{slug}_{station_set}"
    processed = Path(output_root)
    reports = Path(report_root)
    return Phase1EventPaths(
        event_slug=path_slug,
        ingest_data=processed / f"{path_slug}_revori_ingest_v0",
        station_data=processed / f"{path_slug}_revori_station_alerts_v0",
        ingest_report=reports / f"{path_slug}_ingest_v0",
        station_report=reports / f"{path_slug}_station_alerts_v0",
        network_report=reports / f"{path_slug}_network_alert_v0",
    )


def build_event_run_config(
    catalog: Phase1EventCatalog,
    event: Phase1Event,
    output_root: str | Path,
    *,
    stations: tuple[str, ...] | None = None,
    run_id: str | None = None,
) -> RunConfig:
    template = load_config(catalog.ingest_template)
    return replace(
        template,
        run_id=run_id or f"{event.event_id.lower()}_revori_ingest_v0",
        event=EventConfig(
            name=event.event_id,
            start_utc=event.start_utc,
            end_utc=event.end_utc,
        ),
        data=replace(template.data, processed_dir=Path(output_root)),
        stations=template.stations if stations is None else stations,
    )


def _empty_event_result(event: Phase1Event) -> dict[str, object]:
    return {
        "event_id": event.event_id,
        "start_utc": event.start_utc.isoformat(),
        "end_utc": event.end_utc.isoformat(),
        "ingest_status": "not_run",
        "station_alert_status": "not_run",
        "network_alert_status": "not_run",
        "detection_status": "run_failed",
        "general_alert_time": "",
        "triggering_stations": "[]",
        "triggering_station_times": "[]",
        "usable_station_alerts_in_window": 0,
        "excluded_stations": "[]",
        "degraded_stations": "[]",
        "notes": event.notes,
        "error_message": "",
    }


def classify_detection_status(record: dict[str, object] | pd.Series) -> str:
    stage_statuses = [
        str(record.get("ingest_status", "")),
        str(record.get("station_alert_status", "")),
        str(record.get("network_alert_status", "")),
    ]
    if any(status != "ok" for status in stage_statuses):
        return "run_failed"
    alert_time = record.get("general_alert_time", "")
    if pd.notna(alert_time) and str(alert_time).strip():
        return "detected_general_alert"
    return "no_general_alert"


def _station_quality_lists(summary: pd.DataFrame) -> tuple[str, str]:
    quality = summary.assign(
        quality_status=summary["quality_status"].astype(str).str.lower()
    )
    excluded = sorted(quality.loc[quality["quality_status"].eq("exclude"), "station"])
    degraded = sorted(quality.loc[quality["quality_status"].eq("degraded"), "station"])
    return json.dumps(excluded), json.dumps(degraded)


def write_station_availability_report(
    event_id: str,
    station_set: str,
    requested_stations: tuple[str, ...],
    ingest_table: pd.DataFrame,
    station_summary: pd.DataFrame,
    output_dir: str | Path,
) -> dict[str, int]:
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    report_path = destination / "station_availability_report.md"
    valid_counts = ingest_table.groupby("station", observed=True)["value"].count()
    quality = station_summary.set_index("station")["quality_status"].astype(str)
    unavailable = [
        station for station in requested_stations if int(valid_counts.get(station, 0)) == 0
    ]
    retrieved = [station for station in requested_stations if station not in unavailable]
    usable = [station for station in retrieved if quality.get(station) == "usable"]
    degraded = [station for station in retrieved if quality.get(station) == "degraded"]
    excluded = [station for station in retrieved if quality.get(station) == "exclude"]
    metrics = {
        "requested_station_count": len(requested_stations),
        "retrieved_station_count": len(retrieved),
        "usable_station_count": len(usable),
        "degraded_station_count": len(degraded),
        "excluded_station_count": len(excluded),
        "unavailable_station_count": len(unavailable),
    }
    lines = [
        f"# {event_id} {station_set} Station Availability",
        "",
        f"- Requested stations/instruments: {metrics['requested_station_count']}",
        f"- Retrieved with at least one valid observation: {metrics['retrieved_station_count']}",
        f"- Usable: {metrics['usable_station_count']}",
        f"- Degraded: {metrics['degraded_station_count']}",
        f"- Excluded: {metrics['excluded_station_count']}",
        f"- Unavailable: {metrics['unavailable_station_count']}",
        "",
        "Unavailable means that no valid observation was returned anywhere in the event window. Unavailable stations are not treated as evidence against the published Alert Plus method.",
        "",
        "| Station | Valid observations | Availability | Quality |",
        "|---|---:|---|---|",
    ]
    for station in requested_stations:
        count = int(valid_counts.get(station, 0))
        is_unavailable = station in unavailable
        lines.append(
            f"| {station} | {count} | {'unavailable' if is_unavailable else 'retrieved'} | "
            f"{'N/A' if is_unavailable else quality.get(station, 'unknown')} |"
        )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return metrics


def run_phase1_event(
    event_id: str,
    events_path: str | Path,
    station_config_path: str | Path,
    output_root: str | Path,
    report_root: str | Path,
    *,
    force: bool = False,
    raise_on_error: bool = True,
    network_mode: str | None = None,
    network_cooldown_minutes: int | None = None,
    station_set: str | None = None,
) -> dict[str, object]:
    catalog = load_event_catalog(events_path)
    normalized_id = event_id.upper()
    if normalized_id not in catalog.events:
        raise KeyError(f"Unknown event_id {event_id!r}")
    event = catalog.events[normalized_id]
    station_config = load_station_alert_config(station_config_path)
    selected_station_set = resolve_station_set(station_config, station_set)
    effective_network_mode = catalog.network_mode if network_mode is None else network_mode
    effective_network_cooldown = (
        catalog.network_cooldown_minutes
        if network_cooldown_minutes is None
        else network_cooldown_minutes
    )
    paths = build_event_paths(
        normalized_id, output_root, report_root, station_set=station_set
    )
    result = _empty_event_result(event)
    run_config = build_event_run_config(
        catalog,
        event,
        output_root,
        stations=selected_station_set.stations,
        run_id=paths.ingest_data.name,
    )
    result["station_set"] = selected_station_set.name

    try:
        table_path, _, ingest_table = download_event(
            run_config,
            force=force,
            tolerate_station_failures=(
                selected_station_set.name == "alert_plus_table_a2"
            ),
        )
        plot_ingest(table_path, paths.ingest_report, event_id=normalized_id)
        result["ingest_status"] = "ok"
    except Exception as exc:
        result["ingest_status"] = "failed"
        result["error_message"] = f"ingest: {exc}"
        if raise_on_error:
            raise
        return result

    try:
        _, _, station_summary, _ = run_station_alerts(
            table_path,
            station_config_path,
            paths.station_data,
            report_output=paths.station_report,
            event_id=normalized_id,
            zoom_start=(
                pd.Timestamp("2025-11-11T09:30:00Z")
                if normalized_id == "GLE77"
                else None
            ),
            zoom_end=(
                pd.Timestamp("2025-11-11T11:30:00Z")
                if normalized_id == "GLE77"
                else None
            ),
            station_set=selected_station_set.name,
        )
        result["station_alert_status"] = "ok"
        excluded, degraded = _station_quality_lists(station_summary)
        result["excluded_stations"] = excluded
        result["degraded_stations"] = degraded
        availability = write_station_availability_report(
            normalized_id,
            selected_station_set.name,
            selected_station_set.stations,
            ingest_table,
            station_summary,
            paths.ingest_report,
        )
        result.update(availability)
    except Exception as exc:
        result["station_alert_status"] = "failed"
        result["error_message"] = f"station_alert: {exc}"
        if raise_on_error:
            raise
        return result

    try:
        _, _, _, alerts = run_network_alerts(
            paths.station_report / "station_alert_summary.csv",
            paths.station_report / "station_alert_times.csv",
            paths.network_report,
            event_id=normalized_id,
            network_mode=effective_network_mode,
            network_cooldown_minutes=effective_network_cooldown,
        )
        result["network_alert_status"] = "ok"
        if not alerts.empty:
            alert = alerts.iloc[0]
            result["general_alert_time"] = alert["general_alert_time"]
            result["triggering_stations"] = alert["triggering_stations"]
            result["triggering_station_times"] = alert["triggering_station_times"]
            result["usable_station_alerts_in_window"] = int(
                alert["num_usable_station_alerts_in_window"]
            )
        else:
            generate_nondetection_diagnostics(
                normalized_id,
                paths.station_report / "station_alert_summary.csv",
                paths.station_data / "station_features.parquet",
                paths.network_report,
                station_set=selected_station_set.name,
            )
    except Exception as exc:
        result["network_alert_status"] = "failed"
        result["error_message"] = f"network_alert: {exc}"
        if raise_on_error:
            raise
    result["detection_status"] = classify_detection_status(result)
    return result


def write_phase1_summary(
    records: list[dict[str, object]], report_root: str | Path
) -> tuple[Path, Path, pd.DataFrame]:
    destination = Path(report_root) / "phase1_gle_baseline_v0"
    destination.mkdir(parents=True, exist_ok=True)
    frame = pd.DataFrame.from_records(records, columns=PHASE1_SUMMARY_COLUMNS)
    frame["detection_status"] = frame.apply(
        lambda row: classify_detection_status(row), axis=1
    )
    csv_path = destination / "phase1_event_summary.csv"
    md_path = destination / "phase1_event_summary.md"
    frame.to_csv(csv_path, index=False)
    lines = [
        "# Phase 1 GLE Baseline Summary",
        "",
        "Offline `revori` Athens-style baseline runs. These are not real-time replays.",
        "",
        "| Event | Ingest | Station alerts | Network alert | Detection status | General Alert time | Triggering stations | Error |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for row in frame.itertuples(index=False):
        try:
            stations = ", ".join(json.loads(row.triggering_stations))
        except (TypeError, json.JSONDecodeError):
            stations = str(row.triggering_stations)
        lines.append(
            f"| {row.event_id} | {row.ingest_status} | {row.station_alert_status} | "
            f"{row.network_alert_status} | {row.detection_status} | "
            f"{row.general_alert_time or 'None'} | "
            f"{stations or 'None'} | {row.error_message or ''} |"
        )
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return csv_path, md_path, frame


def write_station_threshold_config_report(
    station_config_path: str | Path,
    events_path: str | Path,
    report_root: str | Path,
) -> Path:
    config = load_station_alert_config(station_config_path)
    load_event_catalog(events_path)
    destination = Path(report_root) / "phase1_gle_baseline_v0"
    destination.mkdir(parents=True, exist_ok=True)
    report_path = destination / "station_threshold_config_report.md"
    lines = [
        "# Station Threshold Configuration Report",
        "",
        f"- Station config: `{Path(station_config_path)}`",
        f"- Default `n_sigma`: {config.default_n_sigma:g}",
        "- `alert_plus_table_a2` uses the published Table A2 station-dependent `n_sigma` values supplied for this replication.",
        "- `debug_16` remains a regression/debug set with explicit unverified values and may contain stations not in Table A2, such as MXCO.",
        "- Stations unavailable from NMDB for an event are reported as unavailable; that is not evidence against the published method.",
    ]
    debug = resolve_station_set(config, "debug_16")
    strict = resolve_station_set(config, "alert_plus_table_a2")
    debug_stations = set(debug.stations)
    strict_stations = set(strict.stations)
    for station_set in [debug, strict]:
        lines.extend(
            [
                "",
                f"## {station_set.name}",
                "",
                station_set.description,
                "",
                "| Station | Effective n_sigma | Assignment type | Source | Strict Table A2 | In debug_16 |",
                "|---|---:|---|---|---|---|",
            ]
        )
        for station in station_set.stations:
            metadata = station_set.station_metadata.get(station, {})
            explicit = station in station_set.station_n_sigma
            value = station_set.station_n_sigma.get(station, config.default_n_sigma)
            source_key = metadata.get("n_sigma_source")
            source_metadata = config.n_sigma_sources.get(str(source_key), {})
            source = (
                f"{source_metadata.get('label')} (DOI {source_metadata.get('doi')})"
                if source_metadata
                else "not provided"
            )
            if source_key == "souvatzoglou_2014_table_a2":
                assignment = "published_table_a2"
            elif explicit:
                assignment = "explicit_unverified"
            else:
                assignment = "default"
            lines.append(
                f"| {station} | {value:g} | {assignment} | {source} | "
                f"{'yes' if station in strict_stations else 'no'} | "
                f"{'yes' if station in debug_stations else 'no'} |"
            )
            if metadata.get("note"):
                lines.append(
                    f"| {station} note |  |  | {metadata['note']} |  |  |"
                )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path


EventRunner = Callable[..., dict[str, object]]


def run_phase1_batch(
    events_path: str | Path,
    station_config_path: str | Path,
    output_root: str | Path,
    report_root: str | Path,
    *,
    force: bool = False,
    event_runner: EventRunner = run_phase1_event,
    network_mode: str | None = None,
    network_cooldown_minutes: int | None = None,
    station_set: str | None = None,
) -> tuple[Path, Path, pd.DataFrame]:
    catalog = load_event_catalog(events_path)
    records: list[dict[str, object]] = []
    for event in catalog.events.values():
        try:
            record = event_runner(
                event.event_id,
                events_path,
                station_config_path,
                output_root,
                report_root,
                force=force,
                raise_on_error=False,
                network_mode=network_mode,
                network_cooldown_minutes=network_cooldown_minutes,
                station_set=station_set,
            )
        except Exception as exc:
            record = _empty_event_result(event)
            record["ingest_status"] = "failed"
            record["error_message"] = str(exc)
        records.append(record)
    write_station_threshold_config_report(
        station_config_path, events_path, report_root
    )
    return write_phase1_summary(records, report_root)
