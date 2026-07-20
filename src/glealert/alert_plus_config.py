from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml


DATA_MODES = {"offline_revori", "historical_ori", "arrival_replay"}
ALGORITHM_MODES = {"canonical", "legacy_qc"}


def _utc(value: object | None) -> datetime | None:
    if value is None:
        return None
    parsed = value if isinstance(value, datetime) else datetime.fromisoformat(
        str(value).replace("Z", "+00:00")
    )
    if parsed.tzinfo is None:
        raise ValueError(f"Timestamp must include a UTC offset: {value}")
    return parsed.astimezone(timezone.utc)


def _relative_to(path: Path, value: str | Path) -> Path:
    candidate = Path(value)
    return candidate if candidate.is_absolute() else path.parent / candidate


@dataclass(frozen=True)
class AlertPlusAlgorithmConfig:
    baseline_minutes: int
    baseline_delay_minutes: int
    baseline_required_points: int
    standard_deviation_ddof: int
    station_alert_consecutive_points: int
    station_alert_hold_minutes: int
    network_alert_min_stations: int
    network_alert_window_minutes: int
    qc_mode: str
    station_cooldown_minutes: int | None
    network_cooldown_minutes: int | None


@dataclass(frozen=True)
class AlertPlusDataConfig:
    base_url: str
    dtype: str
    tresolution: int
    yunits: int
    display_null: int
    chunk_hours: int
    raw_dir: Path


@dataclass(frozen=True)
class AlertPlusConfig:
    path: Path
    spec_id: str
    station_config: Path
    event_catalog: Path
    station_set: str
    algorithm: AlertPlusAlgorithmConfig
    data: AlertPlusDataConfig
    payload: dict[str, Any]
    station_config_payload: dict[str, Any]
    event_catalog_payload: dict[str, Any]
    config_sha256: str


@dataclass(frozen=True)
class AlertPlusEvent:
    event_id: str
    start_utc: datetime
    end_utc: datetime
    evaluation_start_utc: datetime
    evaluation_end_utc: datetime
    published_general_alert_utc: datetime | None
    expected_detection: bool
    expected_station_alerts: dict[str, datetime]
    scientific_time_tolerance_minutes: int
    scientific_key_stations: tuple[str, ...]
    scientific_min_key_stations: int
    notes: str
    official_onset_utc: datetime | None
    validation_group: str
    truth_source_url: str
    truth_source_retrieved_utc: datetime | None


def load_alert_plus_config(path: str | Path) -> AlertPlusConfig:
    config_path = Path(path)
    payload = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    algorithm = payload.get("algorithm") or {}
    data = payload.get("data") or {}
    station_path = _relative_to(config_path, payload["station_config"])
    event_path = _relative_to(config_path, payload["event_catalog"])
    station_payload = yaml.safe_load(station_path.read_text(encoding="utf-8")) or {}
    event_payload = yaml.safe_load(event_path.read_text(encoding="utf-8")) or {}
    serialized_bundle = {
        "alert_plus_config": payload,
        "station_config": station_payload,
        "event_catalog": event_payload,
    }
    result = AlertPlusConfig(
        path=config_path,
        spec_id=str(payload["spec_id"]),
        station_config=station_path,
        event_catalog=event_path,
        station_set=str(payload.get("station_set", "alert_plus_table_a2")),
        algorithm=AlertPlusAlgorithmConfig(
            baseline_minutes=int(algorithm.get("baseline_minutes", 60)),
            baseline_delay_minutes=int(algorithm.get("baseline_delay_minutes", 5)),
            baseline_required_points=int(
                algorithm.get("baseline_required_points", 60)
            ),
            standard_deviation_ddof=int(
                algorithm.get("standard_deviation_ddof", 1)
            ),
            station_alert_consecutive_points=int(
                algorithm.get("station_alert_consecutive_points", 3)
            ),
            station_alert_hold_minutes=int(
                algorithm.get("station_alert_hold_minutes", 15)
            ),
            network_alert_min_stations=int(
                algorithm.get("network_alert_min_stations", 3)
            ),
            network_alert_window_minutes=int(
                algorithm.get("network_alert_window_minutes", 15)
            ),
            qc_mode=str(algorithm.get("qc_mode", "canonical")),
            station_cooldown_minutes=(
                None
                if algorithm.get("station_cooldown_minutes") is None
                else int(algorithm["station_cooldown_minutes"])
            ),
            network_cooldown_minutes=(
                None
                if algorithm.get("network_cooldown_minutes") is None
                else int(algorithm["network_cooldown_minutes"])
            ),
        ),
        data=AlertPlusDataConfig(
            base_url=str(data["base_url"]),
            dtype=str(data.get("dtype", "corr_for_efficiency")),
            tresolution=int(data.get("tresolution", 0)),
            yunits=int(data.get("yunits", 0)),
            display_null=int(data.get("display_null", 1)),
            chunk_hours=int(data.get("chunk_hours", 24)),
            raw_dir=Path(data.get("raw_dir", "data/raw_nmdb")),
        ),
        payload=payload,
        station_config_payload=station_payload,
        event_catalog_payload=event_payload,
        config_sha256=hashlib.sha256(
            json.dumps(serialized_bundle, sort_keys=True, default=str).encode("utf-8")
        ).hexdigest(),
    )
    validate_alert_plus_config(result)
    return result


def validate_alert_plus_config(config: AlertPlusConfig) -> None:
    algorithm = config.algorithm
    if algorithm.baseline_minutes < 2:
        raise ValueError("baseline_minutes must be at least 2")
    if not 0 <= algorithm.baseline_delay_minutes:
        raise ValueError("baseline_delay_minutes must not be negative")
    if not 2 <= algorithm.baseline_required_points <= algorithm.baseline_minutes:
        raise ValueError("baseline_required_points must be within the baseline window")
    if algorithm.standard_deviation_ddof not in {0, 1}:
        raise ValueError("standard_deviation_ddof must be 0 or 1")
    if algorithm.station_alert_consecutive_points < 1:
        raise ValueError("station_alert_consecutive_points must be positive")
    if algorithm.station_alert_hold_minutes <= 0:
        raise ValueError("station_alert_hold_minutes must be positive")
    if algorithm.network_alert_min_stations < 2:
        raise ValueError("network_alert_min_stations must be at least 2")
    if algorithm.network_alert_window_minutes <= 0:
        raise ValueError("network_alert_window_minutes must be positive")
    if algorithm.qc_mode not in ALGORITHM_MODES:
        raise ValueError(f"Unknown qc_mode: {algorithm.qc_mode}")
    if algorithm.qc_mode == "canonical" and (
        algorithm.station_cooldown_minutes is not None
        or algorithm.network_cooldown_minutes is not None
    ):
        raise ValueError("Canonical detection must not configure cooldowns")
    if config.data.dtype != "corr_for_efficiency":
        raise ValueError("Alert Plus canonical input must use corr_for_efficiency")


def load_alert_plus_events(path: str | Path) -> dict[str, AlertPlusEvent]:
    catalog_path = Path(path)
    payload = yaml.safe_load(catalog_path.read_text(encoding="utf-8")) or {}
    raw_events = payload.get("events") or {}
    events: dict[str, AlertPlusEvent] = {}
    for raw_id, settings in raw_events.items():
        event_id = str(raw_id).upper()
        expected_station_alerts = {
            str(station).upper(): _utc(timestamp)
            for station, timestamp in (settings.get("expected_station_alerts") or {}).items()
        }
        start = _utc(settings["start_utc"])
        end = _utc(settings["end_utc"])
        evaluation_start = _utc(settings["evaluation_start_utc"])
        evaluation_end = _utc(settings["evaluation_end_utc"])
        if None in {start, end, evaluation_start, evaluation_end}:
            raise ValueError(f"Event {event_id} has an incomplete time window")
        assert start is not None and end is not None
        assert evaluation_start is not None and evaluation_end is not None
        if not start < evaluation_start < evaluation_end <= end:
            raise ValueError(f"Event {event_id} windows are not properly nested")
        if evaluation_start - start < timedelta(hours=6):
            raise ValueError(f"Event {event_id} has less than six hours of warm-up")
        official_onset = _utc(settings.get("official_onset_utc"))
        validation_group = str(
            settings.get("validation_group", "development_reproduction")
        )
        if validation_group not in {
            "development_reproduction",
            "post_publication_validation",
        }:
            raise ValueError(
                f"Event {event_id} has unknown validation_group: {validation_group}"
            )
        if validation_group == "post_publication_validation":
            if official_onset is None:
                raise ValueError(f"Event {event_id} requires official_onset_utc")
            if evaluation_start != official_onset - timedelta(minutes=15):
                raise ValueError(f"Event {event_id} truth window must start onset-15m")
            if evaluation_end != official_onset + timedelta(minutes=120):
                raise ValueError(f"Event {event_id} truth window must end onset+120m")
        events[event_id] = AlertPlusEvent(
            event_id=event_id,
            start_utc=start,
            end_utc=end,
            evaluation_start_utc=evaluation_start,
            evaluation_end_utc=evaluation_end,
            published_general_alert_utc=_utc(
                settings.get("published_general_alert_utc")
            ),
            expected_detection=bool(settings.get("expected_detection", True)),
            expected_station_alerts={
                station: timestamp
                for station, timestamp in expected_station_alerts.items()
                if timestamp is not None
            },
            scientific_time_tolerance_minutes=int(
                settings.get("scientific_time_tolerance_minutes", 5)
            ),
            scientific_key_stations=tuple(
                str(station).upper()
                for station in settings.get("scientific_key_stations", [])
            ),
            scientific_min_key_stations=int(
                settings.get("scientific_min_key_stations", 0)
            ),
            notes=str(settings.get("notes", "")),
            official_onset_utc=official_onset,
            validation_group=validation_group,
            truth_source_url=str(
                settings.get("truth_source_url", payload.get("truth_source_url", ""))
            ),
            truth_source_retrieved_utc=_utc(
                settings.get(
                    "truth_source_retrieved_utc",
                    payload.get("truth_source_retrieved_utc"),
                )
            ),
        )
    if not events:
        raise ValueError("Alert Plus event catalog is empty")
    return events


def table_for_data_mode(data_mode: str) -> str:
    if data_mode not in DATA_MODES:
        raise ValueError(f"Unknown data_mode: {data_mode}")
    if data_mode == "offline_revori":
        return "revori"
    if data_mode == "historical_ori":
        return "ori"
    raise ValueError("arrival_replay requires an observation event stream")
