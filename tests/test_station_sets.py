from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pandas as pd

from glealert.config import DataConfig, EventConfig, RunConfig
from glealert.ingest import download_event
from glealert.nmdb_client import FetchResult
from glealert.phase1 import build_event_paths
from glealert.station_alerts import (
    compute_station_features,
    load_station_alert_config,
    resolve_station_set,
)


ROOT = Path(__file__).resolve().parents[1]
STATION_CONFIG = ROOT / "config" / "stations_gle_alert_plus.yaml"


def test_table_a2_station_set_has_complete_published_metadata() -> None:
    config = load_station_alert_config(STATION_CONFIG)
    station_set = resolve_station_set(config, "alert_plus_table_a2")

    assert len(station_set.stations) == 40
    assert len(set(station_set.stations)) == 40
    assert "MXCO" not in station_set.stations
    assert set(station_set.station_n_sigma) == set(station_set.stations)
    assert all(
        station_set.station_metadata[station]["n_sigma_source"]
        == "souvatzoglou_2014_table_a2"
        for station in station_set.stations
    )


def test_table_a2_key_values_and_jung_verification_note() -> None:
    config = load_station_alert_config(STATION_CONFIG)
    station_set = resolve_station_set(config, "alert_plus_table_a2")

    for station in ["OULU", "NEWK", "FSMT", "INVK", "THUL"]:
        assert station_set.station_n_sigma[station] == 2.0
    for station in ["AATB", "NANM", "TXBY"]:
        assert station_set.station_n_sigma[station] == 3.0
    assert station_set.station_n_sigma["JUNG"] == 4.5
    assert "manual verification" in station_set.station_metadata["JUNG"]["note"]


def test_debug_16_remains_default_and_uses_provisional_values() -> None:
    config = load_station_alert_config(STATION_CONFIG)
    station_set = resolve_station_set(config)

    assert config.default_station_set == "debug_16"
    assert station_set.name == "debug_16"
    assert len(station_set.stations) == 16
    assert "MXCO" in station_set.stations
    assert set(station_set.station_n_sigma.values()) == {2.5}


def test_table_a2_n_sigma_is_used_in_station_features() -> None:
    config = load_station_alert_config(STATION_CONFIG)
    station_set = resolve_station_set(config, "alert_plus_table_a2")
    frame = pd.DataFrame(
        {
            "station": "OULU",
            "timestamp_utc": pd.date_range(
                "2025-01-01T00:00:00Z", periods=70, freq="1min"
            ),
            "value": 100.0,
        }
    )

    features = compute_station_features(
        frame,
        station_n_sigma=station_set.station_n_sigma,
        default_n_sigma=config.default_n_sigma,
    )

    assert features["n_sigma"].eq(2.0).all()


def test_station_set_paths_are_isolated_and_legacy_paths_remain_available(
    tmp_path: Path,
) -> None:
    legacy = build_event_paths("GLE77", tmp_path / "data", tmp_path / "reports")
    debug = build_event_paths(
        "GLE77", tmp_path / "data", tmp_path / "reports", station_set="debug_16"
    )
    strict = build_event_paths(
        "GLE77",
        tmp_path / "data",
        tmp_path / "reports",
        station_set="alert_plus_table_a2",
    )

    assert legacy.station_report.name == "gle77_station_alerts_v0"
    assert debug.station_report.name == "gle77_debug_16_station_alerts_v0"
    assert strict.station_report.name == "gle77_alert_plus_table_a2_station_alerts_v0"
    assert len({legacy.station_report, debug.station_report, strict.station_report}) == 3


def test_failed_station_retrieval_is_recorded_as_unavailable(
    tmp_path: Path, monkeypatch
) -> None:
    start = datetime(2025, 1, 1, tzinfo=timezone.utc)
    config = RunConfig(
        run_id="station_failure",
        event=EventConfig(
            name="TEST",
            start_utc=start,
            end_utc=datetime(2025, 1, 1, 0, 2, tzinfo=timezone.utc),
        ),
        data=DataConfig(
            base_url="https://example.test/query",
            tabchoice="revori",
            dtype="corr_for_efficiency",
            tresolution=0,
            yunits=0,
            display_null=1,
            chunk_hours=24,
            raw_dir=tmp_path / "raw",
            processed_dir=tmp_path / "processed",
        ),
        stations=("OULU", "BADS"),
    )

    def fake_fetch(url: str, raw_dir: Path, *, force: bool = False) -> FetchResult:
        stations = parse_qs(urlparse(url).query)["stations[]"]
        if stations != ["OULU"]:
            raise RuntimeError("station unavailable")
        text = (
            "# NMDB TABLE: Revised original\n"
            "# DATA TYPE: corr_for_efficiency\n"
            "# AVERAGING: No\n"
            "# ORIGINAL RES: 1 min\n"
            "# STATION: OULU\n"
            "  start_date_time   RCORR_E\n"
            "2025-01-01 00:00:00; 100.0\n"
            "2025-01-01 00:01:00; 101.0\n"
        )
        return FetchResult(
            text=text,
            url=url,
            raw_file=tmp_path / "raw" / "oulu.txt",
            retrieved_at_utc=start,
            from_cache=False,
            sha256="test",
        )

    monkeypatch.setattr("glealert.ingest.fetch_ascii", fake_fetch)

    _, manifest_path, table = download_event(
        config, tolerate_station_failures=True
    )

    assert table.loc[table["station"].eq("OULU"), "value"].notna().all()
    assert table.loc[table["station"].eq("BADS"), "value"].isna().all()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    unavailable = [entry for entry in manifest if entry["status"] == "unavailable"]
    assert len(unavailable) == 1
    assert unavailable[0]["stations"] == ["BADS"]


def test_gle77_explicit_debug_16_regression_output_is_unchanged() -> None:
    alerts = pd.read_csv(
        ROOT / "reports" / "gle77_debug_16_network_alert_v0" / "network_alerts.csv"
    )
    alert = alerts.iloc[0]

    assert alert["general_alert_time"] == "2025-11-11T10:16:00+00:00"
    assert json.loads(alert["triggering_stations"]) == ["NEWK", "SOPO", "MXCO"]
