from __future__ import annotations

import json
import threading
import urllib.error
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pandas as pd

from glealert.live import (
    LiveEngine,
    LiveSettings,
    LiveStore,
    WebhookNotifier,
    make_http_server,
)
from glealert.alert_plus_config import load_alert_plus_config
from glealert.canonical import (
    compute_canonical_network_states,
    compute_canonical_station_states,
)
from glealert.station_alerts import load_station_alert_config, resolve_station_set


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "alert_plus_live.yaml"
UTC = timezone.utc


def _settings(database: Path) -> LiveSettings:
    return LiveSettings(
        backfill_hours=6,
        refetch_minutes=90,
        database=database,
        stale_after_minutes=5,
    )


def _fetcher(trigger: bool = True):
    def fetch(config, stations, start, end):
        timestamps = pd.date_range(start, end, freq="1min", inclusive="left", tz="UTC")
        records = []
        trigger_stations = set(stations[:3])
        for station in stations:
            for timestamp in timestamps:
                value = 100.0
                if trigger and station in trigger_stations and timestamp >= timestamps[-3]:
                    value = 110.0
                records.append(
                    {
                        "station": station,
                        "timestamp_utc": timestamp,
                        "value": value,
                        "source_table": "ori",
                        "source_dtype": "corr_for_efficiency",
                        "original_resolution": "1 min",
                        "raw_sha256": "fixture",
                    }
                )
        return pd.DataFrame(records)

    return fetch


def test_live_poll_persists_canonical_general_alert_and_is_idempotent(tmp_path: Path) -> None:
    config = load_alert_plus_config(CONFIG)
    store = LiveStore(tmp_path / "live.sqlite")
    engine = LiveEngine(config, _settings(store.path), store, fetcher=_fetcher())
    now = datetime(2025, 1, 1, 12, 0, tzinfo=UTC)

    status = engine.poll_once(now)
    repeated = engine.poll_once(now)

    assert status["network"]["network_level"] == "alert"
    assert status["network"]["general_alert_started"]
    assert status["station_coverage"] == {"available": 40, "configured": 40}
    events = [event for event in store.events_payload() if event["event_type"] == "general_alert"]
    assert len(events) == 1
    assert events[0]["details"]["time_basis"] == "NMDB station timestamp"
    assert repeated["network"]["timestamp_utc"] == status["network"]["timestamp_utc"]
    with store.connect() as db:
        changed = db.execute("SELECT changed_rows FROM poll_runs ORDER BY id DESC LIMIT 1").fetchone()[0]
    assert changed == 0


def test_live_revision_recomputes_and_retracts_invalidated_event(tmp_path: Path) -> None:
    config = load_alert_plus_config(CONFIG)
    store = LiveStore(tmp_path / "live.sqlite")
    settings = _settings(store.path)
    now = datetime(2025, 1, 1, 12, 0, tzinfo=UTC)
    LiveEngine(config, settings, store, fetcher=_fetcher(True)).poll_once(now)

    corrected = LiveEngine(config, settings, store, fetcher=_fetcher(False))
    status = corrected.poll_once(now)

    assert status["network"]["network_level"] == "quiet"
    general = [event for event in store.events_payload() if event["event_type"] == "general_alert"]
    assert len(general) == 1
    assert general[0]["status"] == "retracted"


def test_live_http_status_events_and_health(tmp_path: Path) -> None:
    config = load_alert_plus_config(CONFIG)
    store = LiveStore(tmp_path / "live.sqlite")
    settings = _settings(store.path)
    now = datetime.now(UTC).replace(second=0, microsecond=0)
    LiveEngine(config, settings, store, fetcher=_fetcher()).poll_once(now)
    server = make_http_server(store, settings, host="127.0.0.1", port=0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        with urllib.request.urlopen(base + "/api/v1/status") as response:
            status = json.load(response)
        with urllib.request.urlopen(base + "/api/v1/events?limit=2") as response:
            events = json.load(response)
        with urllib.request.urlopen(base + "/health") as response:
            health = json.load(response)
        assert status["network"]["network_level"] == "alert"
        assert len(events["events"]) == 2
        assert health == {"healthy": True, "stale": False}
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def test_webhook_is_sent_once_for_repeated_poll(tmp_path: Path) -> None:
    received: list[dict[str, object]] = []

    class Hook(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802
            length = int(self.headers["Content-Length"])
            received.append(json.loads(self.rfile.read(length)))
            self.send_response(204)
            self.end_headers()

        def log_message(self, format, *args):
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Hook)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        config = load_alert_plus_config(CONFIG)
        store = LiveStore(tmp_path / "live.sqlite")
        notifier = WebhookNotifier(store, f"http://127.0.0.1:{server.server_address[1]}")
        engine = LiveEngine(
            config,
            _settings(store.path),
            store,
            fetcher=_fetcher(),
            notifier=notifier,
        )
        now = datetime(2025, 1, 1, 12, 0, tzinfo=UTC)
        engine.poll_once(now)
        engine.poll_once(now)

        assert len(received) == 1
        assert received[0]["type"] == "gle_general_alert"
        assert received[0]["time_basis"].startswith("NMDB station timestamp")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def test_poll_failure_is_recorded_and_later_poll_recovers(tmp_path: Path) -> None:
    config = load_alert_plus_config(CONFIG)
    store = LiveStore(tmp_path / "live.sqlite")
    now = datetime(2025, 1, 1, 12, 0, tzinfo=UTC)

    def failure(*args, **kwargs):
        raise OSError("NMDB fixture outage")

    failed = LiveEngine(config, _settings(store.path), store, fetcher=failure)
    try:
        failed.poll_once(now)
        raise AssertionError("poll should have failed")
    except OSError as exc:
        assert "fixture outage" in str(exc)
    assert "fixture outage" in (store.metadata("last_poll_error") or "")

    recovered = LiveEngine(config, _settings(store.path), store, fetcher=_fetcher())
    status = recovered.poll_once(now)
    assert status["healthy"]
    assert status["last_poll_error"] == ""
    with store.connect() as db:
        statuses = [row[0] for row in db.execute("SELECT status FROM poll_runs ORDER BY id")]
    assert statuses == ["failed", "ok"]


def test_incremental_live_state_matches_one_shot_canonical(tmp_path: Path) -> None:
    config = load_alert_plus_config(CONFIG)
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)
    trigger_times = set(pd.date_range("2025-01-01T11:57Z", periods=5, freq="1min"))

    def absolute_fetcher(config, stations, start, end):
        timestamps = pd.date_range(start, end, freq="1min", inclusive="left", tz="UTC")
        return pd.DataFrame(
            [
                {
                    "station": station,
                    "timestamp_utc": timestamp,
                    "value": 110.0
                    if station in set(stations[:3]) and timestamp in trigger_times
                    else 100.0,
                    "source_table": "ori",
                    "source_dtype": "corr_for_efficiency",
                    "original_resolution": "1 min",
                    "raw_sha256": "fixture",
                }
                for station in stations
                for timestamp in timestamps
            ]
        )

    store = LiveStore(tmp_path / "live.sqlite")
    engine = LiveEngine(
        config, _settings(store.path), store, fetcher=absolute_fetcher
    )
    engine.poll_once(datetime(2025, 1, 1, 12, 0, tzinfo=UTC))
    engine.poll_once(datetime(2025, 1, 1, 12, 2, tzinfo=UTC))

    observations = store.observations_between(
        pd.Timestamp("2025-01-01T06:00Z"), pd.Timestamp("2025-01-01T12:02Z")
    )
    expected_stations = compute_canonical_station_states(
        observations,
        station_n_sigma=station_set.station_n_sigma,
        baseline_minutes=config.algorithm.baseline_minutes,
        baseline_delay_minutes=config.algorithm.baseline_delay_minutes,
        baseline_required_points=config.algorithm.baseline_required_points,
        standard_deviation_ddof=config.algorithm.standard_deviation_ddof,
        station_alert_consecutive_points=config.algorithm.station_alert_consecutive_points,
    )
    expected_network = compute_canonical_network_states(
        expected_stations,
        min_stations=config.algorithm.network_alert_min_stations,
        window_minutes=config.algorithm.network_alert_window_minutes,
    )
    latest = pd.Timestamp("2025-01-01T12:01Z")
    actual_stations = store.station_state_at(latest).sort_values("station")
    expected_latest = expected_stations[
        expected_stations["timestamp_utc"] == latest
    ].sort_values("station")
    assert actual_stations["station_level"].tolist() == expected_latest["station_level"].tolist()
    assert actual_stations["consecutive_exceedances"].tolist() == expected_latest[
        "consecutive_exceedances"
    ].tolist()
    actual_network = store.network_state_at(latest)
    expected_row = expected_network[expected_network["timestamp_utc"] == latest].iloc[0]
    assert actual_network is not None
    assert actual_network["network_level"] == expected_row["network_level"]
    assert bool(actual_network["general_alert_active"]) == bool(
        expected_row["general_alert_active"]
    )
