from __future__ import annotations

import pandas as pd
import pytest

from glealert.reporting import calculate_coverage_summaries


def synthetic_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": ["A", "A", "A", "B", "B", "B", "B"],
            "timestamp_utc": pd.to_datetime(
                [
                    "2025-11-11T00:00:00Z",
                    "2025-11-11T00:01:00Z",
                    "2025-11-11T00:03:00Z",
                    "2025-11-11T00:00:00Z",
                    "2025-11-11T00:01:00Z",
                    "2025-11-11T00:02:00Z",
                    "2025-11-11T00:03:00Z",
                ],
                utc=True,
            ),
            "value": [10.0, None, 13.0, 20.0, 21.0, None, 23.0],
        }
    )


def test_coverage_summary_counts_absent_rows_and_null_values_as_missing() -> None:
    coverage, stations = calculate_coverage_summaries(synthetic_data())

    overall = coverage.iloc[0]
    assert overall["overall_row_count"] == 7
    assert overall["station_count"] == 2
    assert overall["start_timestamp_utc"] == "2025-11-11T00:00:00+00:00"
    assert overall["end_timestamp_utc"] == "2025-11-11T00:03:00+00:00"
    assert overall["expected_minutes_per_station"] == 4
    assert overall["total_missing_observations"] == 3
    assert overall["missing_fraction"] == pytest.approx(3 / 8)

    by_station = stations.set_index("station")
    assert by_station.loc["A", "observed_minutes"] == 2
    assert by_station.loc["A", "missing_minutes"] == 2
    assert by_station.loc["A", "missing_fraction"] == pytest.approx(0.5)
    assert by_station.loc["B", "observed_minutes"] == 3
    assert by_station.loc["B", "missing_minutes"] == 1
    assert by_station.loc["B", "missing_fraction"] == pytest.approx(0.25)


def test_station_summary_reports_first_and_last_valid_timestamps() -> None:
    _, stations = calculate_coverage_summaries(synthetic_data())
    by_station = stations.set_index("station")

    assert by_station.loc["A", "first_valid_timestamp"] == "2025-11-11T00:00:00+00:00"
    assert by_station.loc["A", "last_valid_timestamp"] == "2025-11-11T00:03:00+00:00"
    assert by_station.loc["B", "first_valid_timestamp"] == "2025-11-11T00:00:00+00:00"
    assert by_station.loc["B", "last_valid_timestamp"] == "2025-11-11T00:03:00+00:00"


def test_summary_rejects_duplicate_station_timestamps() -> None:
    data = synthetic_data()
    duplicated = pd.concat([data, data.iloc[[0]]], ignore_index=True)

    with pytest.raises(ValueError, match="duplicate station/timestamp"):
        calculate_coverage_summaries(duplicated)
