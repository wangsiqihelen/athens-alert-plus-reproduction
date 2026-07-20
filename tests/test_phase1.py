from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from glealert.phase1 import (
    PHASE1_SUMMARY_COLUMNS,
    build_event_paths,
    classify_detection_status,
    load_event_catalog,
    run_phase1_batch,
    write_phase1_summary,
)
from glealert.sensitivity import generate_sensitivity_grid, run_sensitivity
from glealert.station_alerts import load_station_alert_config


ROOT = Path(__file__).resolve().parents[1]


def _catalog_text(events: str) -> str:
    template = ROOT / "config" / "run_gle77_revori.yaml"
    return f'ingest_template: "{template}"\nevents:\n{events}'


def _record(event_id: str) -> dict[str, object]:
    return dict.fromkeys(PHASE1_SUMMARY_COLUMNS, "") | {
        "event_id": event_id,
        "start_utc": "2025-01-01T00:00:00+00:00",
        "end_utc": "2025-01-02T00:00:00+00:00",
        "ingest_status": "ok",
        "station_alert_status": "ok",
        "network_alert_status": "ok",
        "triggering_stations": "[]",
        "triggering_station_times": "[]",
        "usable_station_alerts_in_window": 0,
        "excluded_stations": "[]",
        "degraded_stations": "[]",
    }


def test_event_catalog_parses_editable_windows(tmp_path: Path) -> None:
    path = tmp_path / "events.yaml"
    path.write_text(
        _catalog_text(
            "  GLE_TEST:\n"
            "    start_utc: 2025-01-01T00:00:00Z\n"
            "    end_utc: 2025-01-04T00:00:00Z\n"
            "    notes: synthetic event\n"
        ),
        encoding="utf-8",
    )

    catalog = load_event_catalog(path)

    event = catalog.events["GLE_TEST"]
    assert event.start_utc.isoformat() == "2025-01-01T00:00:00+00:00"
    assert event.end_utc.isoformat() == "2025-01-04T00:00:00+00:00"
    assert event.notes == "synthetic event"
    assert catalog.network_mode == "single_event"
    assert catalog.network_cooldown_minutes == 360


def test_single_event_path_construction_uses_lowercase_event_id(tmp_path: Path) -> None:
    paths = build_event_paths("GLE73", tmp_path / "data", tmp_path / "reports")

    assert paths.ingest_data.name == "gle73_revori_ingest_v0"
    assert paths.station_data.name == "gle73_revori_station_alerts_v0"
    assert paths.ingest_report.name == "gle73_ingest_v0"
    assert paths.station_report.name == "gle73_station_alerts_v0"
    assert paths.network_report.name == "gle73_network_alert_v0"


def test_batch_runner_continues_after_one_event_failure(tmp_path: Path) -> None:
    catalog_path = tmp_path / "events.yaml"
    catalog_path.write_text(
        _catalog_text(
            "  BAD:\n"
            "    start_utc: 2025-01-01T00:00:00Z\n"
            "    end_utc: 2025-01-02T00:00:00Z\n"
            "  GOOD:\n"
            "    start_utc: 2025-02-01T00:00:00Z\n"
            "    end_utc: 2025-02-02T00:00:00Z\n"
        ),
        encoding="utf-8",
    )
    calls: list[str] = []

    def fake_runner(event_id: str, *args: object, **kwargs: object) -> dict[str, object]:
        calls.append(event_id)
        if event_id == "BAD":
            raise RuntimeError("synthetic failure")
        return _record(event_id)

    _, _, summary = run_phase1_batch(
        catalog_path,
        ROOT / "config" / "stations_gle_alert_plus.yaml",
        tmp_path / "processed",
        tmp_path / "reports",
        event_runner=fake_runner,
    )

    assert calls == ["BAD", "GOOD"]
    by_event = summary.set_index("event_id")
    assert by_event.loc["BAD", "ingest_status"] == "failed"
    assert "synthetic failure" in by_event.loc["BAD", "error_message"]
    assert by_event.loc["GOOD", "network_alert_status"] == "ok"


def test_gle77_regression_can_be_checked_from_existing_outputs() -> None:
    alerts = pd.read_csv(ROOT / "reports/gle77_network_alert_v0/network_alerts.csv")
    alert = alerts.iloc[0]

    assert alert["general_alert_time"] == "2025-11-11T10:16:00+00:00"
    assert json.loads(alert["triggering_stations"]) == ["NEWK", "SOPO", "MXCO"]
    assert alert["num_usable_station_alerts_in_window"] == 9


def test_station_n_sigma_supports_explicit_and_default_entries(tmp_path: Path) -> None:
    config_path = tmp_path / "stations.yaml"
    config_path.write_text(
        "default_n_sigma: 2.5\n"
        "stations:\n"
        "  A:\n"
        "    n_sigma: 3.1\n"
        "    n_sigma_source: test source\n"
        "  B:\n"
        "    latitude: 45.0\n",
        encoding="utf-8",
    )

    config = load_station_alert_config(config_path)

    assert config.station_n_sigma["A"] == 3.1
    assert "B" not in config.station_n_sigma
    assert config.default_n_sigma == 2.5
    assert config.station_metadata["A"]["n_sigma_source"] == "test source"


def test_phase1_summary_aggregation_writes_csv_and_markdown(tmp_path: Path) -> None:
    record = _record("GLE_TEST")
    record["general_alert_time"] = "2025-01-01T12:00:00+00:00"
    record["triggering_stations"] = '["A","B","C"]'

    csv_path, md_path, summary = write_phase1_summary([record], tmp_path)

    assert csv_path.exists()
    assert md_path.exists()
    assert summary.columns.tolist() == PHASE1_SUMMARY_COLUMNS
    assert "A, B, C" in md_path.read_text(encoding="utf-8")


def test_detection_status_distinguishes_detection_nondetection_and_failure() -> None:
    detected = _record("DETECTED")
    detected["general_alert_time"] = "2025-01-01T12:00:00+00:00"
    nondetected = _record("NOT_DETECTED")
    failed = _record("FAILED")
    failed["network_alert_status"] = "failed"

    assert classify_detection_status(detected) == "detected_general_alert"
    assert classify_detection_status(nondetected) == "no_general_alert"
    assert classify_detection_status(failed) == "run_failed"


def test_sensitivity_grid_contains_all_requested_combinations() -> None:
    grid = generate_sensitivity_grid()

    assert len(grid) == 3 * 3 * 3 * 2 * 2
    assert {
        "consecutive_exceedances": 3,
        "network_station_threshold": 3,
        "station_cooldown_minutes": 180,
        "include_degraded_stations": False,
        "qc_filtering": True,
    } in grid


def test_sensitivity_runner_accepts_an_arbitrary_event_id(tmp_path: Path) -> None:
    timestamps = pd.date_range("2020-01-01T00:00:00Z", periods=70, freq="1min")
    frames = []
    for station in ["A", "B", "C"]:
        values = [100.0] * 70
        values[65:68] = [115.0, 115.0, 115.0]
        frames.append(
            pd.DataFrame(
                {"station": station, "timestamp_utc": timestamps, "value": values}
            )
        )
    input_path = tmp_path / "input.parquet"
    pd.concat(frames, ignore_index=True).to_parquet(input_path, index=False)
    config_path = tmp_path / "stations.yaml"
    config_path.write_text("default_n_sigma: 2.5\n", encoding="utf-8")
    baseline_grid = [
        {
            "consecutive_exceedances": 3,
            "network_station_threshold": 3,
            "station_cooldown_minutes": 180,
            "include_degraded_stations": False,
            "qc_filtering": True,
        }
    ]

    _, report_path, results = run_sensitivity(
        input_path,
        config_path,
        tmp_path / "sensitivity",
        event_id="GLE_TEST",
        parameter_grid=baseline_grid,
    )

    assert bool(results.iloc[0]["detects_general_alert"])
    assert "# GLE_TEST Sensitivity Report" in report_path.read_text(encoding="utf-8")
