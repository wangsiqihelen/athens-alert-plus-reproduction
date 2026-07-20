from __future__ import annotations

import json
import math
import os
import sqlite3
import threading
import time
import urllib.error
import urllib.request
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Callable
from urllib.parse import parse_qs, urlparse

import pandas as pd

from .alert_plus_config import AlertPlusConfig, load_alert_plus_config
from .canonical import (
    CanonicalNetworkRuntime,
    CanonicalStationRuntime,
    compute_canonical_network_states_with_runtime,
    compute_canonical_station_states_with_runtime,
)
from .config import DataConfig, EventConfig, RunConfig
from .ingest import download_event
from .station_alerts import load_station_alert_config, resolve_station_set


UTC = timezone.utc


def _utc_now() -> datetime:
    return datetime.now(UTC)


def _iso(value: object | None) -> str | None:
    if value is None or pd.isna(value):
        return None
    return pd.Timestamp(value).tz_convert("UTC").isoformat()


def _float_or_none(value: object) -> float | None:
    if value is None or pd.isna(value):
        return None
    number = float(value)
    return number if math.isfinite(number) else None


@dataclass(frozen=True)
class LiveSettings:
    poll_seconds: int = 60
    poll_offset_seconds: int = 15
    backfill_hours: int = 6
    refetch_minutes: int = 90
    retention_days: int = 30
    raw_retention_hours: int = 24
    stale_after_minutes: int = 5
    database: Path = Path("data/live/alert_plus.sqlite")
    host: str = "0.0.0.0"
    port: int = 8080
    webhook_env: str = "GLEALERT_WEBHOOK_URL"


def load_live_settings(path: str | Path) -> tuple[AlertPlusConfig, LiveSettings]:
    config = load_alert_plus_config(path)
    raw = dict(config.payload.get("live") or {})
    settings = LiveSettings(
        poll_seconds=int(raw.get("poll_seconds", 60)),
        poll_offset_seconds=int(raw.get("poll_offset_seconds", 15)),
        backfill_hours=int(raw.get("backfill_hours", 6)),
        refetch_minutes=int(raw.get("refetch_minutes", 90)),
        retention_days=int(raw.get("retention_days", 30)),
        raw_retention_hours=int(raw.get("raw_retention_hours", 24)),
        stale_after_minutes=int(raw.get("stale_after_minutes", 5)),
        database=Path(raw.get("database", "data/live/alert_plus.sqlite")),
        host=str(raw.get("host", "0.0.0.0")),
        port=int(raw.get("port", 8080)),
        webhook_env=str(raw.get("webhook_env", "GLEALERT_WEBHOOK_URL")),
    )
    if settings.poll_seconds < 1 or settings.backfill_hours < 2:
        raise ValueError("live poll_seconds must be positive and backfill_hours >= 2")
    if (
        settings.refetch_minutes < 1
        or settings.retention_days < 1
        or settings.raw_retention_hours < 1
    ):
        raise ValueError(
            "live refetch_minutes, retention_days and raw_retention_hours must be positive"
        )
    if not 0 <= settings.poll_offset_seconds < 60:
        raise ValueError("live poll_offset_seconds must be between 0 and 59")
    if not 1 <= settings.port <= 65535:
        raise ValueError("live port must be between 1 and 65535")
    return config, settings


class LiveStore:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path, timeout=30)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA journal_mode=WAL")
        connection.execute("PRAGMA foreign_keys=ON")
        return connection

    def initialize(self) -> None:
        with self.connect() as db:
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS observations (
                    station TEXT NOT NULL,
                    timestamp_utc TEXT NOT NULL,
                    value REAL,
                    first_seen_utc TEXT NOT NULL,
                    last_seen_utc TEXT NOT NULL,
                    first_value_seen_utc TEXT,
                    source_table TEXT NOT NULL,
                    source_dtype TEXT NOT NULL,
                    raw_sha256 TEXT,
                    PRIMARY KEY (station, timestamp_utc)
                );
                CREATE TABLE IF NOT EXISTS station_states (
                    station TEXT NOT NULL,
                    timestamp_utc TEXT NOT NULL,
                    value REAL,
                    canonical_value_valid INTEGER NOT NULL,
                    baseline_valid_points INTEGER NOT NULL,
                    baseline_mean REAL,
                    baseline_std REAL,
                    n_sigma REAL NOT NULL,
                    threshold REAL,
                    excess REAL,
                    exceeds_threshold INTEGER NOT NULL,
                    consecutive_exceedances INTEGER NOT NULL,
                    station_level TEXT NOT NULL,
                    station_alert_active INTEGER NOT NULL,
                    station_alert_started INTEGER NOT NULL,
                    station_alert_ended INTEGER NOT NULL,
                    station_alert_start_time TEXT,
                    station_alert_elapsed_minutes INTEGER,
                    PRIMARY KEY (station, timestamp_utc)
                );
                CREATE INDEX IF NOT EXISTS station_states_time
                    ON station_states(timestamp_utc);
                CREATE TABLE IF NOT EXISTS network_states (
                    timestamp_utc TEXT PRIMARY KEY,
                    network_level TEXT NOT NULL,
                    active_alert_station_count INTEGER NOT NULL,
                    active_alert_stations TEXT NOT NULL,
                    general_alert_active INTEGER NOT NULL,
                    general_alert_started INTEGER NOT NULL,
                    general_alert_ended INTEGER NOT NULL,
                    general_alert_time TEXT,
                    triggering_stations TEXT NOT NULL,
                    triggering_station_start_times TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS events (
                    event_id TEXT PRIMARY KEY,
                    event_type TEXT NOT NULL,
                    event_time_utc TEXT NOT NULL,
                    station TEXT,
                    status TEXT NOT NULL,
                    details_json TEXT NOT NULL,
                    ended_at_utc TEXT,
                    created_at_utc TEXT NOT NULL,
                    updated_at_utc TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS events_time ON events(event_time_utc);
                CREATE TABLE IF NOT EXISTS notifications (
                    event_id TEXT PRIMARY KEY REFERENCES events(event_id),
                    status TEXT NOT NULL,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    next_attempt_utc TEXT,
                    sent_at_utc TEXT,
                    last_error TEXT
                );
                CREATE TABLE IF NOT EXISTS poll_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    started_at_utc TEXT NOT NULL,
                    finished_at_utc TEXT,
                    status TEXT NOT NULL,
                    rows_received INTEGER NOT NULL DEFAULT 0,
                    changed_rows INTEGER NOT NULL DEFAULT 0,
                    error_message TEXT
                );
                CREATE TABLE IF NOT EXISTS metadata (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                """
            )
            observation_columns = {
                row["name"] for row in db.execute("PRAGMA table_info(observations)")
            }
            if "first_value_seen_utc" not in observation_columns:
                db.execute(
                    "ALTER TABLE observations ADD COLUMN first_value_seen_utc TEXT"
                )

    def metadata(self, key: str) -> str | None:
        with self.connect() as db:
            row = db.execute("SELECT value FROM metadata WHERE key=?", (key,)).fetchone()
        return None if row is None else str(row["value"])

    def set_metadata(self, key: str, value: str) -> None:
        with self.connect() as db:
            db.execute(
                "INSERT INTO metadata(key,value) VALUES (?,?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (key, value),
            )

    def begin_poll(self, started: datetime) -> int:
        with self.connect() as db:
            cursor = db.execute(
                "INSERT INTO poll_runs(started_at_utc,status) VALUES (?, 'running')",
                (started.isoformat(),),
            )
            return int(cursor.lastrowid)

    def finish_poll(
        self,
        poll_id: int,
        *,
        status: str,
        rows: int = 0,
        changed: int = 0,
        error: str | None = None,
        finished: datetime | None = None,
    ) -> None:
        finished = finished or _utc_now()
        with self.connect() as db:
            db.execute(
                "UPDATE poll_runs SET finished_at_utc=?,status=?,rows_received=?,"
                "changed_rows=?,error_message=? WHERE id=?",
                (finished.isoformat(), status, rows, changed, error, poll_id),
            )
        if status == "ok":
            self.set_metadata("last_successful_poll_utc", finished.isoformat())
            self.set_metadata("last_poll_error", "")
        else:
            self.set_metadata("last_poll_error", error or status)

    def upsert_observations(self, frame: pd.DataFrame, seen_at: datetime) -> list[pd.Timestamp]:
        changed: list[pd.Timestamp] = []
        now_text = seen_at.isoformat()
        with self.connect() as db:
            for row in frame.itertuples(index=False):
                station = str(row.station).upper()
                timestamp = _iso(row.timestamp_utc)
                assert timestamp is not None
                value = _float_or_none(row.value)
                unavailable = str(
                    getattr(row, "original_resolution", "") or ""
                ).lower() == "unavailable"
                existing = db.execute(
                    "SELECT value FROM observations WHERE station=? AND timestamp_utc=?",
                    (station, timestamp),
                ).fetchone()
                if unavailable and existing is not None:
                    continue
                old = None if existing is None else existing["value"]
                differs = existing is None or (old is None) != (value is None) or (
                    old is not None and value is not None and float(old) != value
                )
                if differs:
                    changed.append(pd.Timestamp(timestamp))
                source_table = str(getattr(row, "source_table", "ori"))
                source_dtype = str(getattr(row, "source_dtype", "corr_for_efficiency"))
                raw_sha = str(getattr(row, "raw_sha256", "") or "")
                db.execute(
                    """
                    INSERT INTO observations(
                        station,timestamp_utc,value,first_seen_utc,last_seen_utc,first_value_seen_utc,
                        source_table,source_dtype,raw_sha256
                    ) VALUES (?,?,?,?,?,?,?,?,?)
                    ON CONFLICT(station,timestamp_utc) DO UPDATE SET
                        value=excluded.value,last_seen_utc=excluded.last_seen_utc,
                        first_value_seen_utc=COALESCE(
                            observations.first_value_seen_utc,
                            excluded.first_value_seen_utc
                        ),
                        source_table=excluded.source_table,
                        source_dtype=excluded.source_dtype,raw_sha256=excluded.raw_sha256
                    """,
                    (
                        station,
                        timestamp,
                        value,
                        now_text,
                        now_text,
                        now_text if value is not None else None,
                        source_table,
                        source_dtype,
                        raw_sha,
                    ),
                )
        return changed

    def observation_bounds(self) -> tuple[pd.Timestamp | None, pd.Timestamp | None]:
        with self.connect() as db:
            row = db.execute(
                "SELECT MIN(timestamp_utc) AS first, MAX(timestamp_utc) AS last FROM observations"
            ).fetchone()
        if row is None or row["first"] is None:
            return None, None
        return pd.Timestamp(row["first"]), pd.Timestamp(row["last"])

    def observations_between(self, start: pd.Timestamp, end_exclusive: pd.Timestamp) -> pd.DataFrame:
        with self.connect() as db:
            rows = db.execute(
                "SELECT station,timestamp_utc,value FROM observations "
                "WHERE timestamp_utc>=? AND timestamp_utc<? ORDER BY station,timestamp_utc",
                (_iso(start), _iso(end_exclusive)),
            ).fetchall()
        frame = pd.DataFrame([dict(row) for row in rows], columns=["station", "timestamp_utc", "value"])
        if not frame.empty:
            frame["timestamp_utc"] = pd.to_datetime(frame["timestamp_utc"], utc=True)
            frame["value"] = pd.to_numeric(frame["value"], errors="coerce").astype("Float64")
        return frame

    def station_state_at(self, timestamp: pd.Timestamp) -> pd.DataFrame:
        with self.connect() as db:
            rows = db.execute(
                "SELECT * FROM station_states WHERE timestamp_utc=? ORDER BY station",
                (_iso(timestamp),),
            ).fetchall()
        return pd.DataFrame([dict(row) for row in rows])

    def network_state_at(self, timestamp: pd.Timestamp) -> dict[str, object] | None:
        with self.connect() as db:
            row = db.execute(
                "SELECT * FROM network_states WHERE timestamp_utc=?", (_iso(timestamp),)
            ).fetchone()
        return None if row is None else dict(row)

    def replace_states_from(
        self,
        start: pd.Timestamp,
        station_states: pd.DataFrame,
        network_states: pd.DataFrame,
        now: datetime,
    ) -> None:
        start_text = _iso(start)
        with self.connect() as db:
            db.execute("DELETE FROM station_states WHERE timestamp_utc>=?", (start_text,))
            db.execute("DELETE FROM network_states WHERE timestamp_utc>=?", (start_text,))
            station_records = []
            for row in station_states.itertuples(index=False):
                station_records.append(
                    (
                        str(row.station), _iso(row.timestamp_utc), _float_or_none(row.value),
                        int(row.canonical_value_valid), int(row.baseline_valid_points),
                        _float_or_none(row.baseline_mean), _float_or_none(row.baseline_std),
                        float(row.n_sigma), _float_or_none(row.threshold), _float_or_none(row.excess),
                        int(row.exceeds_threshold), int(row.consecutive_exceedances),
                        str(row.station_level), int(row.station_alert_active),
                        int(row.station_alert_started), int(row.station_alert_ended),
                        _iso(row.station_alert_start_time),
                        None if pd.isna(row.station_alert_elapsed_minutes) else int(row.station_alert_elapsed_minutes),
                    )
                )
            db.executemany(
                "INSERT INTO station_states VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                station_records,
            )
            network_records = [
                (
                    _iso(row.timestamp_utc), str(row.network_level),
                    int(row.active_alert_station_count), str(row.active_alert_stations),
                    int(row.general_alert_active), int(row.general_alert_started),
                    int(row.general_alert_ended), _iso(row.general_alert_time),
                    str(row.triggering_stations), str(row.triggering_station_start_times),
                )
                for row in network_states.itertuples(index=False)
            ]
            db.executemany(
                "INSERT INTO network_states VALUES (?,?,?,?,?,?,?,?,?,?)", network_records
            )
            self._sync_events(db, start, station_states, network_states, now)

    def _sync_events(
        self,
        db: sqlite3.Connection,
        start: pd.Timestamp,
        station_states: pd.DataFrame,
        network_states: pd.DataFrame,
        now: datetime,
    ) -> None:
        now_text = now.isoformat()
        detected_ids: set[str] = set()
        for row in station_states[station_states["station_alert_started"]].itertuples(index=False):
            timestamp = _iso(row.timestamp_utc)
            event_id = f"station:{row.station}:{timestamp}"
            detected_ids.add(event_id)
            details = json.dumps({"level": "alert", "n_sigma": float(row.n_sigma)}, separators=(",", ":"))
            db.execute(
                """
                INSERT INTO events VALUES (?,?,?,?,?,?,?,?,?)
                ON CONFLICT(event_id) DO UPDATE SET status='detected',
                    details_json=excluded.details_json,updated_at_utc=excluded.updated_at_utc
                """,
                (event_id, "station_alert", timestamp, str(row.station), "detected", details, None, now_text, now_text),
            )
        for row in network_states[network_states["general_alert_started"]].itertuples(index=False):
            timestamp = _iso(row.timestamp_utc)
            event_id = f"general:{timestamp}"
            detected_ids.add(event_id)
            details = json.dumps(
                {
                    "triggering_stations": json.loads(row.triggering_stations),
                    "triggering_station_start_times": json.loads(row.triggering_station_start_times),
                    "active_alert_station_count": int(row.active_alert_station_count),
                    "time_basis": "NMDB station timestamp",
                },
                separators=(",", ":"),
            )
            db.execute(
                """
                INSERT INTO events VALUES (?,?,?,?,?,?,?,?,?)
                ON CONFLICT(event_id) DO UPDATE SET status='detected',
                    details_json=excluded.details_json,updated_at_utc=excluded.updated_at_utc
                """,
                (event_id, "general_alert", timestamp, None, "detected", details, None, now_text, now_text),
            )
            db.execute(
                "INSERT OR IGNORE INTO notifications(event_id,status) VALUES (?, 'pending')",
                (event_id,),
            )
        existing = db.execute(
            "SELECT event_id FROM events WHERE event_time_utc>=? AND status!='retracted'",
            (_iso(start),),
        ).fetchall()
        for event in existing:
            if event["event_id"] not in detected_ids:
                db.execute(
                    "UPDATE events SET status='retracted',updated_at_utc=? WHERE event_id=?",
                    (now_text, event["event_id"]),
                )

    def pending_notifications(self, now: datetime) -> list[dict[str, object]]:
        with self.connect() as db:
            rows = db.execute(
                """
                SELECT n.*,e.event_type,e.event_time_utc,e.details_json,e.status AS event_status
                FROM notifications n JOIN events e USING(event_id)
                WHERE n.status!='sent' AND e.status!='retracted'
                  AND (n.next_attempt_utc IS NULL OR n.next_attempt_utc<=?)
                ORDER BY e.event_time_utc
                """,
                (now.isoformat(),),
            ).fetchall()
        return [dict(row) for row in rows]

    def notification_result(self, event_id: str, *, error: str | None, now: datetime) -> None:
        with self.connect() as db:
            current = db.execute(
                "SELECT attempts FROM notifications WHERE event_id=?", (event_id,)
            ).fetchone()
            attempts = int(current["attempts"]) + 1
            if error is None:
                db.execute(
                    "UPDATE notifications SET status='sent',attempts=?,sent_at_utc=?,"
                    "next_attempt_utc=NULL,last_error=NULL WHERE event_id=?",
                    (attempts, now.isoformat(), event_id),
                )
            else:
                delay = min(3600, 30 * (2 ** min(attempts - 1, 7)))
                db.execute(
                    "UPDATE notifications SET status='retry',attempts=?,next_attempt_utc=?,"
                    "last_error=? WHERE event_id=?",
                    (attempts, (now + timedelta(seconds=delay)).isoformat(), error[:1000], event_id),
                )

    def prune(self, before: datetime) -> None:
        boundary = before.isoformat()
        with self.connect() as db:
            db.execute("DELETE FROM observations WHERE timestamp_utc<?", (boundary,))
            db.execute("DELETE FROM station_states WHERE timestamp_utc<?", (boundary,))
            db.execute("DELETE FROM network_states WHERE timestamp_utc<?", (boundary,))

    def status_payload(self, *, stale_after_minutes: int = 5, now: datetime | None = None) -> dict[str, object]:
        now = now or _utc_now()
        with self.connect() as db:
            network = db.execute(
                "SELECT * FROM network_states ORDER BY timestamp_utc DESC LIMIT 1"
            ).fetchone()
            latest_time = None if network is None else network["timestamp_utc"]
            stations = [] if latest_time is None else db.execute(
                "SELECT s.station,s.timestamp_utc,s.value,s.threshold,s.n_sigma,s.station_level,"
                "s.consecutive_exceedances,s.station_alert_active,s.station_alert_start_time,"
                "o.first_value_seen_utc "
                "FROM station_states s LEFT JOIN observations o "
                "ON o.station=s.station AND o.timestamp_utc=s.timestamp_utc "
                "WHERE s.timestamp_utc=? ORDER BY s.station",
                (latest_time,),
            ).fetchall()
            coverage = 0 if not stations else sum(row["value"] is not None for row in stations)
        last_success = self.metadata("last_successful_poll_utc")
        age_minutes = None
        if last_success:
            age_minutes = (pd.Timestamp(now) - pd.Timestamp(last_success)).total_seconds() / 60
        stale = last_success is None or age_minutes is None or age_minutes > stale_after_minutes
        network_payload = None if network is None else dict(network)
        if network_payload:
            for key in ("general_alert_active", "general_alert_started", "general_alert_ended"):
                network_payload[key] = bool(network_payload[key])
            for key in ("active_alert_stations", "triggering_stations", "triggering_station_start_times"):
                network_payload[key] = json.loads(network_payload[key])
        station_payload = []
        for row in stations:
            item = dict(row)
            item["station_alert_active"] = bool(item["station_alert_active"])
            first_value = item.pop("first_value_seen_utc")
            item["data_latency_minutes"] = (
                None
                if first_value is None
                else round(
                    (pd.Timestamp(first_value) - pd.Timestamp(item["timestamp_utc"]))
                    .total_seconds()
                    / 60,
                    3,
                )
            )
            station_payload.append(item)
        configured = int(self.metadata("configured_station_count") or len(stations))
        return {
            "service": "glealert-live",
            "scientific_method": "Athens GLE Alert+ 2014 canonical",
            "time_basis": "NMDB station timestamp; not Athens server time",
            "healthy": not stale,
            "stale": stale,
            "last_successful_poll_utc": last_success,
            "last_poll_error": self.metadata("last_poll_error"),
            "station_coverage": {"available": coverage, "configured": configured},
            "network": network_payload,
            "stations": station_payload,
        }

    def events_payload(self, limit: int = 100) -> list[dict[str, object]]:
        limit = max(1, min(int(limit), 1000))
        with self.connect() as db:
            rows = db.execute(
                "SELECT * FROM events ORDER BY event_time_utc DESC LIMIT ?", (limit,)
            ).fetchall()
        result = []
        for row in rows:
            item = dict(row)
            item["details"] = json.loads(item.pop("details_json"))
            result.append(item)
        return result


def _runtime_from_previous(
    store: LiveStore,
    start: pd.Timestamp,
    stations: tuple[str, ...],
    config: AlertPlusConfig,
) -> dict[str, CanonicalStationRuntime] | None:
    previous = start - pd.Timedelta(minutes=1)
    state_rows = store.station_state_at(previous)
    if len(state_rows) != len(stations):
        return None
    algorithm = config.algorithm
    history_start = previous - pd.Timedelta(
        minutes=algorithm.baseline_minutes + algorithm.baseline_delay_minutes
    )
    history = store.observations_between(history_start, start)
    expected = algorithm.baseline_minutes + algorithm.baseline_delay_minutes + 1
    runtimes: dict[str, CanonicalStationRuntime] = {}
    indexed_states = state_rows.set_index("station")
    for station in stations:
        rows = history[history["station"] == station].sort_values("timestamp_utc")
        if len(rows) != expected:
            return None
        values = [math.nan if pd.isna(value) else float(value) for value in rows["value"]]
        baseline = values[: algorithm.baseline_minutes]
        delay = values[algorithm.baseline_minutes :]
        prior = indexed_states.loc[station]
        valid = [value for value in baseline if math.isfinite(value)]
        start_time = prior["station_alert_start_time"]
        parsed_start = None if pd.isna(start_time) else pd.Timestamp(start_time)
        runtimes[station] = CanonicalStationRuntime(
            delay_values=deque(delay),
            baseline_values=deque(baseline),
            baseline_sum=sum(valid),
            baseline_sum_squares=sum(value * value for value in valid),
            baseline_valid_points=len(valid),
            consecutive_exceedances=int(prior["consecutive_exceedances"]),
            alert_active=bool(prior["station_alert_active"]),
            alert_start_time=parsed_start,
            alert_expires_at=(
                None
                if parsed_start is None
                else parsed_start
                + pd.Timedelta(minutes=algorithm.station_alert_hold_minutes)
            ),
            last_timestamp=previous,
        )
    return runtimes


def _network_runtime_from_previous(store: LiveStore, start: pd.Timestamp) -> CanonicalNetworkRuntime | None:
    previous = start - pd.Timedelta(minutes=1)
    row = store.network_state_at(previous)
    if row is None:
        return None
    starts = tuple(pd.Timestamp(value) for value in json.loads(str(row["triggering_station_start_times"])))
    general_time = row["general_alert_time"]
    station_rows = store.station_state_at(previous)
    recent_station_starts = {
        str(item.station): pd.Timestamp(item.station_alert_start_time)
        for item in station_rows.itertuples(index=False)
        if item.station_alert_start_time is not None
        and not pd.isna(item.station_alert_start_time)
    }
    recent_station_starts.update(
        dict(zip(json.loads(str(row["triggering_stations"])), starts, strict=False))
    )
    return CanonicalNetworkRuntime(
        general_alert_active=bool(row["general_alert_active"]),
        general_alert_time=None if general_time is None else pd.Timestamp(general_time),
        triggering_stations=tuple(json.loads(str(row["triggering_stations"]))),
        triggering_start_times=starts,
        recent_station_starts=recent_station_starts,
        last_timestamp=previous,
    )


def recompute_from(
    store: LiveStore,
    config: AlertPlusConfig,
    stations: tuple[str, ...],
    station_n_sigma: dict[str, float],
    changed_start: pd.Timestamp,
    end_exclusive: pd.Timestamp,
    *,
    now: datetime,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    runtimes = _runtime_from_previous(store, changed_start, stations, config)
    start = changed_start
    if runtimes is None:
        first, _ = store.observation_bounds()
        if first is None:
            raise ValueError("No observations are available for canonical calculation")
        start = first
    observations = store.observations_between(start, end_exclusive)
    if observations.empty:
        raise ValueError("No observations fall inside the recomputation interval")
    station_states, _ = compute_canonical_station_states_with_runtime(
        observations,
        station_n_sigma=station_n_sigma,
        baseline_minutes=config.algorithm.baseline_minutes,
        baseline_delay_minutes=config.algorithm.baseline_delay_minutes,
        baseline_required_points=config.algorithm.baseline_required_points,
        standard_deviation_ddof=config.algorithm.standard_deviation_ddof,
        station_alert_consecutive_points=config.algorithm.station_alert_consecutive_points,
        station_alert_hold_minutes=config.algorithm.station_alert_hold_minutes,
        runtime_states=runtimes,
    )
    network_runtime = _network_runtime_from_previous(store, start)
    network_states, _ = compute_canonical_network_states_with_runtime(
        station_states,
        min_stations=config.algorithm.network_alert_min_stations,
        window_minutes=config.algorithm.network_alert_window_minutes,
        runtime_state=network_runtime,
    )
    store.replace_states_from(start, station_states, network_states, now)
    return station_states, network_states


def fetch_live_window(
    config: AlertPlusConfig,
    stations: tuple[str, ...],
    start: datetime,
    end_exclusive: datetime,
) -> pd.DataFrame:
    with TemporaryDirectory(prefix="glealert-live-") as temp:
        run = RunConfig(
            run_id="poll",
            event=EventConfig(name="LIVE", start_utc=start, end_utc=end_exclusive),
            data=DataConfig(
                base_url=config.data.base_url,
                tabchoice="ori",
                dtype=config.data.dtype,
                tresolution=config.data.tresolution,
                yunits=config.data.yunits,
                display_null=config.data.display_null,
                chunk_hours=config.data.chunk_hours,
                raw_dir=config.data.raw_dir,
                processed_dir=Path(temp),
            ),
            stations=stations,
        )
        _, _, frame = download_event(run, force=True, tolerate_station_failures=True)
    return frame


class WebhookNotifier:
    def __init__(self, store: LiveStore, url: str | None):
        self.store = store
        self.url = url

    def deliver_pending(self, now: datetime | None = None) -> None:
        if not self.url:
            return
        now = now or _utc_now()
        for event in self.store.pending_notifications(now):
            payload = {
                "type": "gle_general_alert",
                "method": "Athens GLE Alert+ 2014 canonical",
                "event_id": event["event_id"],
                "event_time_utc": event["event_time_utc"],
                "time_basis": "NMDB station timestamp; not Athens server time",
                "details": json.loads(str(event["details_json"])),
            }
            request = urllib.request.Request(
                self.url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            error = None
            try:
                with urllib.request.urlopen(request, timeout=10) as response:
                    if not 200 <= response.status < 300:
                        raise RuntimeError(f"Webhook returned HTTP {response.status}")
            except (urllib.error.URLError, OSError, RuntimeError) as exc:
                error = str(exc)
            self.store.notification_result(str(event["event_id"]), error=error, now=now)


FetchFunction = Callable[[AlertPlusConfig, tuple[str, ...], datetime, datetime], pd.DataFrame]


class LiveEngine:
    def __init__(
        self,
        config: AlertPlusConfig,
        settings: LiveSettings,
        store: LiveStore,
        *,
        fetcher: FetchFunction = fetch_live_window,
        notifier: WebhookNotifier | None = None,
    ):
        station_config = load_station_alert_config(config.station_config)
        station_set = resolve_station_set(station_config, config.station_set)
        if config.station_set != "alert_plus_table_a2" or len(station_set.stations) != 40:
            raise ValueError("Live canonical mode requires the 40-station Table A2 set")
        self.config = config
        self.settings = settings
        self.store = store
        self.stations = station_set.stations
        self.station_n_sigma = station_set.station_n_sigma
        self.fetcher = fetcher
        self.notifier = notifier or WebhookNotifier(
            store, os.environ.get(settings.webhook_env)
        )
        self.store.set_metadata("config_sha256", config.config_sha256)
        self.store.set_metadata("data_mode", "live_ori")
        self.store.set_metadata("configured_station_count", str(len(self.stations)))

    def poll_once(self, now: datetime | None = None) -> dict[str, object]:
        now = (now or _utc_now()).astimezone(UTC)
        poll_id = self.store.begin_poll(now)
        end = pd.Timestamp(now).floor("min").to_pydatetime()
        _, latest = self.store.observation_bounds()
        start = (
            end - timedelta(hours=self.settings.backfill_hours)
            if latest is None
            else end - timedelta(minutes=self.settings.refetch_minutes)
        )
        try:
            frame = self.fetcher(self.config, self.stations, start, end)
            changed = self.store.upsert_observations(frame, now)
            if changed:
                recompute_from(
                    self.store,
                    self.config,
                    self.stations,
                    self.station_n_sigma,
                    min(changed),
                    pd.Timestamp(end),
                    now=now,
                )
            self.notifier.deliver_pending(now)
            self.store.prune(now - timedelta(days=self.settings.retention_days))
            self._prune_raw_cache(now)
            self.store.finish_poll(
                poll_id, status="ok", rows=len(frame), changed=len(changed), finished=now
            )
            return self.store.status_payload(
                stale_after_minutes=self.settings.stale_after_minutes, now=now
            )
        except Exception as exc:
            self.store.finish_poll(poll_id, status="failed", error=str(exc), finished=now)
            raise

    def _prune_raw_cache(self, now: datetime) -> None:
        raw_dir = self.config.data.raw_dir
        if not raw_dir.exists() or not raw_dir.is_dir():
            return
        cutoff = now.timestamp() - self.settings.raw_retention_hours * 3600
        for path in raw_dir.glob("nmdb_*.txt"):
            if path.is_file() and path.stat().st_mtime < cutoff:
                path.unlink()

    def run_forever(self) -> None:
        while True:
            now = _utc_now()
            try:
                self.poll_once(now)
            except Exception as exc:
                print(f"live poll failed: {exc}", flush=True)
            current = _utc_now()
            if self.settings.poll_seconds == 60:
                target = current.replace(second=self.settings.poll_offset_seconds, microsecond=0)
                if target <= current:
                    target += timedelta(minutes=1)
                delay = (target - current).total_seconds()
            else:
                delay = self.settings.poll_seconds
            time.sleep(max(0.1, delay))


_DASHBOARD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>GLE Alert+</title><style>
body{font:15px system-ui;margin:2rem;background:#10151d;color:#e9eef5}h1{margin-bottom:.2rem}
.card{background:#18212d;border-radius:10px;padding:1rem;margin:1rem 0}.quiet{color:#76d39b}.watch{color:#f1d36b}.warning{color:#ff9f5a}.alert{color:#ff6464}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:.45rem;border-bottom:1px solid #314052}small{color:#9baabd}
</style></head><body><h1>Athens Alert+ method</h1><small>Near-real-time NMDB station timestamps; not Athens server time</small>
<div class="card" id="network">Loading…</div><div class="card"><h2>Stations</h2><table><thead><tr><th>Station</th><th>Level</th><th>Value</th><th>Threshold</th><th>Consecutive</th></tr></thead><tbody id="stations"></tbody></table></div>
<script>async function refresh(){let r=await fetch('/api/v1/status'),d=await r.json(),n=d.network||{};
document.getElementById('network').innerHTML=`<h2 class="${n.network_level||'quiet'}">${(n.network_level||'no data').toUpperCase()}</h2><div>Minute: ${n.timestamp_utc||'—'} · Active stations: ${n.active_alert_station_count||0} · Service: ${d.stale?'STALE':'HEALTHY'}</div>`;
document.getElementById('stations').innerHTML=d.stations.map(s=>`<tr><td>${s.station}</td><td class="${s.station_level}">${s.station_level}</td><td>${s.value??'—'}</td><td>${s.threshold==null?'—':s.threshold.toFixed(2)}</td><td>${s.consecutive_exceedances}</td></tr>`).join('')}
refresh();setInterval(refresh,30000)</script></body></html>"""


def make_http_server(
    store: LiveStore,
    settings: LiveSettings,
    *,
    host: str | None = None,
    port: int | None = None,
) -> ThreadingHTTPServer:
    class Handler(BaseHTTPRequestHandler):
        def _send(self, payload: bytes, content_type: str, status: int = 200) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            if parsed.path == "/":
                self._send(_DASHBOARD.encode("utf-8"), "text/html; charset=utf-8")
                return
            if parsed.path in {"/api/v1/status", "/api/v1/stations"}:
                payload = store.status_payload(stale_after_minutes=settings.stale_after_minutes)
                if parsed.path.endswith("stations"):
                    payload = {"stations": payload["stations"]}
                self._send(json.dumps(payload, default=str).encode("utf-8"), "application/json")
                return
            if parsed.path == "/api/v1/events":
                limit = int(parse_qs(parsed.query).get("limit", ["100"])[0])
                self._send(json.dumps({"events": store.events_payload(limit)}, default=str).encode("utf-8"), "application/json")
                return
            if parsed.path == "/health":
                payload = store.status_payload(stale_after_minutes=settings.stale_after_minutes)
                status = HTTPStatus.OK if payload["healthy"] else HTTPStatus.SERVICE_UNAVAILABLE
                self._send(json.dumps({"healthy": payload["healthy"], "stale": payload["stale"]}).encode("utf-8"), "application/json", int(status))
                return
            self._send(b'{"error":"not found"}', "application/json", 404)

        def log_message(self, format: str, *args: object) -> None:
            print(f"http {self.address_string()} {format % args}", flush=True)

    return ThreadingHTTPServer((host or settings.host, port or settings.port), Handler)


def start_http_thread(server: ThreadingHTTPServer) -> threading.Thread:
    thread = threading.Thread(target=server.serve_forever, name="glealert-http", daemon=True)
    thread.start()
    return thread


def run_live(
    config_path: str | Path,
    *,
    database: str | Path | None = None,
    host: str | None = None,
    port: int | None = None,
    once: bool = False,
    no_http: bool = False,
) -> dict[str, object] | None:
    config, settings = load_live_settings(config_path)
    if database is not None:
        settings = LiveSettings(**{**settings.__dict__, "database": Path(database)})
    store = LiveStore(settings.database)
    engine = LiveEngine(config, settings, store)
    if once:
        return engine.poll_once()
    server = None
    if not no_http:
        server = make_http_server(store, settings, host=host, port=port)
        start_http_thread(server)
        print(f"GLE Alert+ status page: http://{host or settings.host}:{port or settings.port}", flush=True)
    try:
        engine.run_forever()
    finally:
        if server is not None:
            server.shutdown()
            server.server_close()
    return None
