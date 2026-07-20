from __future__ import annotations

import pandas as pd

from glealert.public_site import SUMMARY_COLUMNS, _aggregate, _station_metrics


def test_public_aggregate_separates_development_and_post_publication() -> None:
    records = []
    for event_id, group, outcome in [
        ("GLE59", "development_reproduction", "REPRODUCED"),
        ("GLE68", "development_reproduction", "EXPECTED_MISS"),
        ("GLE72", "post_publication_validation", "FN"),
        ("GLE73", "post_publication_validation", "TP"),
    ]:
        record = {column: "" for column in SUMMARY_COLUMNS}
        record.update(
            event_id=event_id,
            validation_group=group,
            historical_ori_outcome=outcome,
        )
        records.append(record)
    report = _aggregate(pd.DataFrame.from_records(records, columns=SUMMARY_COLUMNS))

    assert "TP: **1**" in report
    assert "FN: **1**" in report
    assert "Event recall: **50.0%**" in report
    assert "False-positive rate not yet established" in report
    assert "TN is intentionally not defined" in report


def test_station_metrics_classifies_warning_and_requires_complete_baseline() -> None:
    rows = pd.DataFrame({
        "timestamp_utc": pd.date_range("2017-09-10T16:00:00Z", periods=3, freq="min"),
        "canonical_value_valid": [True, True, True],
        "threshold": [100.0, 100.0, pd.NA],
        "station_alert_started": [False, False, False],
        "consecutive_exceedances": [1, 2, 0],
        "n_sigma": [2.5, 2.5, 2.5],
        "excess": [1.0, 2.0, pd.NA],
    })

    metrics = _station_metrics(rows)

    assert metrics["status"] == "Warning"
    assert metrics["measurement_coverage"] == 1.0
    assert metrics["baseline_ready_minutes"] == 2
    assert metrics["max_run"] == 2
