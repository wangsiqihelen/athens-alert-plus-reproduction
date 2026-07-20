from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class EventConfig:
    name: str
    start_utc: datetime
    end_utc: datetime


@dataclass(frozen=True)
class DataConfig:
    base_url: str
    tabchoice: str
    dtype: str
    tresolution: int
    yunits: int
    display_null: int
    chunk_hours: int
    raw_dir: Path
    processed_dir: Path


@dataclass(frozen=True)
class RunConfig:
    run_id: str
    event: EventConfig
    data: DataConfig
    stations: tuple[str, ...]


def _utc_datetime(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError(f"Timestamp must include a UTC offset: {value}")
    return parsed.astimezone(timezone.utc)


def load_config(path: str | Path) -> RunConfig:
    config_path = Path(path)
    payload: dict[str, Any] = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    event = payload["event"]
    data = payload["data"]
    stations = tuple(dict.fromkeys(station.upper() for station in payload["stations"]))
    if not stations:
        raise ValueError("At least one station is required")

    start = _utc_datetime(event["extended_start_utc"])
    end = _utc_datetime(event["extended_end_utc"])
    if start >= end:
        raise ValueError("Event start must be earlier than event end")

    return RunConfig(
        run_id=payload["run_id"],
        event=EventConfig(name=event["name"], start_utc=start, end_utc=end),
        data=DataConfig(
            base_url=data["base_url"],
            tabchoice=data.get("tabchoice", "revori"),
            dtype=data.get("dtype", "corr_for_efficiency"),
            tresolution=int(data.get("tresolution", 0)),
            yunits=int(data.get("yunits", 0)),
            display_null=int(data.get("display_null", 1)),
            chunk_hours=int(data.get("chunk_hours", 24)),
            raw_dir=Path(data.get("raw_dir", "data/raw_nmdb")),
            processed_dir=Path(data.get("processed_dir", "data/processed")),
        ),
        stations=stations,
    )
