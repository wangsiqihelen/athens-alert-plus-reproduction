from __future__ import annotations

from pathlib import Path

import pandas as pd

from glealert.nondetection import (
    TABLE_A2_THRESHOLD_CAVEAT,
    THRESHOLD_CAVEAT,
    find_near_miss_windows,
    generate_nondetection_diagnostics,
    summarize_station_availability,
)


START = pd.Timestamp("2020-01-01T00:00:00Z")


def _summary(statuses: dict[str, str]) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": list(statuses),
            "quality_status": list(statuses.values()),
            "missing_or_invalid_fraction": 0.0,
            "threshold_exceedances": 3,
            "raw_alert_events": 1,
            "cleaned_alert_events": 1,
        }
    )


def _features(
    rows: list[tuple[str, int, bool, bool]],
) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": [row[0] for row in rows],
            "timestamp_utc": [START + pd.Timedelta(minutes=row[1]) for row in rows],
            "value": 110.0,
            "detector_value": 110.0,
            "station_alert_event_raw": [row[2] for row in rows],
            "station_alert_event": [row[3] for row in rows],
            "consecutive_exceedances": 3,
            "is_invalid_for_detector": False,
            "is_extreme_one_minute_change": False,
            "one_minute_pct_change": 1.0,
        }
    )


def test_near_miss_window_detects_two_usable_stations() -> None:
    near_misses = find_near_miss_windows(
        _summary({"A": "usable", "B": "usable"}),
        _features([("A", 0, True, True), ("B", 5, True, True)]),
    )

    first = near_misses.iloc[0]
    assert first["num_distinct_usable_cleaned_stations"] == 2
    assert bool(first["would_trigger_with_two_station_threshold"])


def test_near_miss_detects_three_raw_events_but_fewer_cleaned_events() -> None:
    near_misses = find_near_miss_windows(
        _summary({"A": "usable", "B": "usable", "C": "usable"}),
        _features(
            [
                ("A", 0, True, True),
                ("B", 5, True, True),
                ("C", 10, True, False),
            ]
        ),
    )

    first = near_misses.iloc[0]
    assert first["raw_event_count"] == 3
    assert first["cleaned_event_count"] == 2
    assert bool(first["three_raw_events_fewer_cleaned_events"])


def test_nondetection_diagnostic_files_are_generated(tmp_path: Path) -> None:
    summary = _summary({"A": "usable", "B": "usable"})
    features = _features([("A", 0, True, True), ("B", 5, True, True)])
    summary_path = tmp_path / "summary.csv"
    features_path = tmp_path / "features.parquet"
    summary.to_csv(summary_path, index=False)
    features.to_parquet(features_path, index=False)

    report, near_miss_csv, timeline, near_misses = generate_nondetection_diagnostics(
        "GLE_TEST", summary_path, features_path, tmp_path / "report"
    )

    assert report.exists()
    assert near_miss_csv.exists()
    assert timeline.exists()
    assert len(near_misses) >= 1
    report_text = report.read_text(encoding="utf-8")
    assert "General Alert: not detected" in report_text
    assert THRESHOLD_CAVEAT in report_text


def test_nondetection_report_caveat_is_selected_by_station_set(
    tmp_path: Path,
) -> None:
    summary = _summary({"A": "usable", "B": "usable"})
    features = _features([("A", 0, True, True), ("B", 5, True, True)])
    summary_path = tmp_path / "summary.csv"
    features_path = tmp_path / "features.parquet"
    summary.to_csv(summary_path, index=False)
    features.to_parquet(features_path, index=False)

    report, _, _, _ = generate_nondetection_diagnostics(
        "GLE_TEST",
        summary_path,
        features_path,
        tmp_path / "report",
        station_set="alert_plus_table_a2",
    )

    report_text = report.read_text(encoding="utf-8")
    assert TABLE_A2_THRESHOLD_CAVEAT in report_text
    assert THRESHOLD_CAVEAT not in report_text


def test_station_availability_splits_unavailable_from_retrieved_excluded() -> None:
    summary = pd.DataFrame(
        {
            "station": ["A", "B", "C", "D"],
            "quality_status": ["usable", "degraded", "exclude", "exclude"],
            "valid_values": [10, 9, 0, 5],
        }
    )

    counts = summarize_station_availability(summary)

    assert counts == {
        "usable": 1,
        "degraded": 1,
        "exclude": 2,
        "retrieved_excluded": 1,
        "unavailable": 1,
    }


def test_nondetection_report_describes_qc_and_near_miss_scope(
    tmp_path: Path,
) -> None:
    summary = _summary({"A": "usable", "B": "usable", "C": "exclude"})
    summary["valid_values"] = [3, 3, 0]
    features = _features(
        [
            ("A", 0, True, True),
            ("B", 5, True, True),
            ("C", 7, False, False),
        ]
    )
    features.loc[1, "is_invalid_for_detector"] = True
    features.loc[1, "is_extreme_one_minute_change"] = True
    features.loc[1, "one_minute_pct_change"] = 30.0
    summary_path = tmp_path / "summary.csv"
    features_path = tmp_path / "features.parquet"
    summary.to_csv(summary_path, index=False)
    features.to_parquet(features_path, index=False)

    report, _, _, _ = generate_nondetection_diagnostics(
        "GLE_TEST", summary_path, features_path, tmp_path / "report"
    )

    report_text = report.read_text(encoding="utf-8")
    assert "Retrieved but excluded stations: 0" in report_text
    assert "Unavailable stations: 1" in report_text
    assert "full-window diagnostic, not an event-onset-only count" in report_text
    assert "sliding diagnostic windows" in report_text
