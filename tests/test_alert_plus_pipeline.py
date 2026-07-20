from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd

from glealert.alert_plus_config import load_alert_plus_config
from glealert.alert_plus_pipeline import run_alert_plus_event
from glealert.station_alerts import load_station_alert_config, resolve_station_set


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "alert_plus_2014.yaml"


def test_canonical_config_is_hashed_and_resolves_exact_table_a2() -> None:
    config = load_alert_plus_config(CONFIG)
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)

    assert len(config.config_sha256) == 64
    assert config.algorithm.station_alert_hold_minutes == 15
    assert len(station_set.stations) == len(set(station_set.stations)) == 40
    assert "MXCO" not in station_set.stations
    assert set(station_set.station_n_sigma) == set(station_set.stations)


def test_run_publish_is_atomic_and_manifest_hashes_match(
    tmp_path: Path, monkeypatch
) -> None:
    config = load_alert_plus_config(CONFIG)
    station_config = load_station_alert_config(config.station_config)
    station_set = resolve_station_set(station_config, config.station_set)
    timestamps = pd.date_range("2017-09-09", periods=70, freq="1min", tz="UTC")
    frame = pd.DataFrame(
        [
            {"station": station, "timestamp_utc": timestamp, "value": 100.0}
            for station in station_set.stations
            for timestamp in timestamps
        ]
    )

    def fake_download(ingest_config, **kwargs):
        output = ingest_config.data.processed_dir / ingest_config.run_id
        output.mkdir(parents=True, exist_ok=True)
        table_path = output / "nm_counts_1min.parquet"
        frame.to_parquet(table_path, index=False)
        manifest_path = output / "retrieval_manifest.json"
        manifest_path.write_text(
            json.dumps(
                [
                    {
                        "url": "https://example.test",
                        "raw_file": "raw.txt",
                        "raw_sha256": "abc",
                        "tabchoice": ingest_config.data.tabchoice,
                        "dtype": ingest_config.data.dtype,
                        "status": "ok",
                        "stations": list(station_set.stations),
                    }
                ]
            ),
            encoding="utf-8",
        )
        return table_path, manifest_path, frame.copy()

    monkeypatch.setattr("glealert.alert_plus_pipeline.download_event", fake_download)
    first = run_alert_plus_event(CONFIG, "GLE72", output_root=tmp_path)
    stale = first.output_dir / "stale_nondetection.md"
    stale.write_text("stale", encoding="utf-8")
    second = run_alert_plus_event(
        CONFIG, "GLE72", output_root=tmp_path, overwrite=True
    )

    assert first.output_dir == second.output_dir
    assert not stale.exists()
    manifest = json.loads(second.run_manifest.read_text(encoding="utf-8"))
    assert manifest["status"] == "complete"
    assert manifest["configuration"]["config_sha256"] == config.config_sha256
    assert manifest["real_time_replay_status"] == "blocked_by_arrival_data"
    for relative, expected_hash in manifest["output_sha256"].items():
        actual = hashlib.sha256((second.output_dir / relative).read_bytes()).hexdigest()
        assert actual == expected_hash
