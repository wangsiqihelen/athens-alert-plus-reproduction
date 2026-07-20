from __future__ import annotations

import json

import numpy as np
import pandas as pd
import pandas.testing as pdt
import pytest

from glealert.canonical import (
    CanonicalNetworkRuntime,
    compute_canonical_network_states,
    compute_canonical_network_states_with_runtime,
    compute_canonical_station_states,
    compute_canonical_station_states_chunked,
)


def _station_frame(values: list[object], station: str = "TEST") -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": station,
            "timestamp_utc": pd.date_range("2025-01-01", periods=len(values), freq="1min", tz="UTC"),
            "value": values,
        }
    )


def test_baseline_uses_t_minus_65_through_t_minus_6_inclusively() -> None:
    values = [float(value) for value in range(1, 61)] + [10_000.0] * 5 + [100.0]
    result = compute_canonical_station_states(
        _station_frame(values), station_n_sigma={"TEST": 2.0}
    )
    row = result.iloc[65]

    assert row["baseline_valid_points"] == 60
    assert row["baseline_mean"] == pytest.approx(np.mean(np.arange(1.0, 61.0)))
    assert row["baseline_std"] == pytest.approx(np.std(np.arange(1.0, 61.0), ddof=1))
    assert row["threshold"] == pytest.approx(
        np.mean(np.arange(1.0, 61.0)) + 2 * np.std(np.arange(1.0, 61.0), ddof=1)
    )


def test_missing_baseline_point_invalidates_threshold_and_current_is_excluded() -> None:
    values: list[object] = [100.0] * 60 + [100.0] * 5 + [1_000_000.0]
    values[20] = pd.NA
    result = compute_canonical_station_states(
        _station_frame(values), station_n_sigma={"TEST": 2.0}
    )
    row = result.iloc[65]

    assert row["baseline_valid_points"] == 59
    assert pd.isna(row["threshold"])
    assert not row["exceeds_threshold"]


def test_station_state_machine_enters_holds_for_15_minutes_and_exits() -> None:
    baseline = [99.0, 101.0] * 30
    values = baseline + [100.0] * 5 + [100.0, 110.0, 110.0, 110.0] + [100.0] * 16
    states = compute_canonical_station_states(
        _station_frame(values), station_n_sigma={"TEST": 2.0}
    ).iloc[65:85].reset_index(drop=True)

    assert states.loc[:2, "station_level"].tolist() == ["quiet", "watch", "warning"]
    assert states.loc[3:17, "station_level"].tolist() == ["alert"] * 15
    assert states.loc[18, "station_level"] == "quiet"
    assert states["station_alert_started"].sum() == 1
    assert states.loc[3, "station_alert_started"]
    assert states["station_alert_ended"].sum() == 1
    assert states.loc[18, "station_alert_ended"]
    assert states.loc[3:17, "station_alert_elapsed_minutes"].tolist() == list(range(15))


def test_station_hold_does_not_extend_or_retrigger_on_new_exceedances() -> None:
    baseline = [99.0, 101.0] * 30
    values = baseline + [100.0] * 5 + [110.0] * 25
    states = compute_canonical_station_states(
        _station_frame(values), station_n_sigma={"TEST": 2.0}
    ).iloc[65:].reset_index(drop=True)

    assert states["station_alert_started"].sum() == 1
    assert states.loc[2, "station_alert_started"]
    assert states.loc[17, "station_alert_ended"]
    assert not states.loc[17, "station_alert_active"]

    chunked = compute_canonical_station_states_chunked(
        _station_frame(values),
        chunk_minutes=7,
        station_n_sigma={"TEST": 2.0},
    )
    one_shot = compute_canonical_station_states(
        _station_frame(values), station_n_sigma={"TEST": 2.0}
    )
    pdt.assert_frame_equal(chunked, one_shot, check_exact=True)


def test_station_calculation_is_prefix_causal_and_chunk_equivalent() -> None:
    values = [99.0, 101.0] * 40
    frame = _station_frame(values)
    kwargs = {"station_n_sigma": {"TEST": 2.0}}
    prefix = compute_canonical_station_states(frame.iloc[:72], **kwargs)
    full = compute_canonical_station_states(frame, **kwargs).iloc[:72].reset_index(drop=True)
    chunked = compute_canonical_station_states_chunked(frame, chunk_minutes=17, **kwargs)
    one_shot = compute_canonical_station_states(frame, **kwargs)

    pdt.assert_frame_equal(prefix, full, check_exact=True)
    pdt.assert_frame_equal(chunked, one_shot, check_exact=True)


def _network_fixture(starts: dict[str, int], ends: dict[str, int] | None = None) -> pd.DataFrame:
    ends = ends or {}
    timestamps = pd.date_range("2025-01-01", periods=25, freq="1min", tz="UTC")
    records = []
    for station, start in starts.items():
        for minute, timestamp in enumerate(timestamps):
            active = minute >= start and minute < ends.get(station, 100)
            records.append(
                {
                    "station": station,
                    "timestamp_utc": timestamp,
                    "station_alert_active": active,
                    "station_alert_started": minute == start,
                    "station_alert_start_time": timestamps[start] if active else pd.NaT,
                }
            )
    return pd.DataFrame(records)


def test_network_alert_uses_active_intervals_and_third_start_minute() -> None:
    network = compute_canonical_network_states(
        _network_fixture({"A": 0, "B": 5, "C": 10})
    )
    start = network[network["general_alert_started"]].iloc[0]

    assert start["timestamp_utc"] == pd.Timestamp("2025-01-01T00:10:00Z")
    assert json.loads(start["triggering_stations"]) == ["A", "B", "C"]
    assert network.loc[10, "general_alert_active"]


def test_network_alert_ends_once_and_simultaneous_starts_are_sorted() -> None:
    network = compute_canonical_network_states(
        _network_fixture({"C": 2, "A": 2, "B": 2}, {"A": 12, "B": 12, "C": 12})
    )
    start = network[network["general_alert_started"]].iloc[0]

    assert json.loads(start["triggering_stations"]) == ["A", "B", "C"]
    assert network["general_alert_ended"].sum() == 1
    assert network.loc[18, "general_alert_ended"]
    assert not network.loc[18, "general_alert_active"]


def test_network_alert_uses_station_starts_even_if_first_interval_ends_early() -> None:
    network = compute_canonical_network_states(
        _network_fixture({"A": 0, "B": 5, "C": 10}, {"A": 9})
    )
    assert network["general_alert_started"].any()


@pytest.mark.parametrize(("last_start", "expected"), [(15, True), (16, False)])
def test_network_window_boundary_is_inclusive(last_start: int, expected: bool) -> None:
    network = compute_canonical_network_states(
        _network_fixture({"A": 0, "B": 5, "C": last_start})
    )
    assert bool(network["general_alert_started"].any()) is expected


def test_network_recent_station_starts_cross_chunk_boundary() -> None:
    fixture = _network_fixture({"A": 0, "B": 5, "C": 10})
    first = fixture[fixture["timestamp_utc"] < pd.Timestamp("2025-01-01T00:10:00Z")]
    second = fixture[fixture["timestamp_utc"] >= pd.Timestamp("2025-01-01T00:10:00Z")]
    runtime = CanonicalNetworkRuntime()
    first_result, runtime = compute_canonical_network_states_with_runtime(
        first, runtime_state=runtime
    )
    second_result, runtime = compute_canonical_network_states_with_runtime(
        second, runtime_state=runtime
    )
    chunked = pd.concat([first_result, second_result], ignore_index=True)
    one_shot = compute_canonical_network_states(fixture)

    pdt.assert_frame_equal(chunked, one_shot, check_exact=True)
    assert chunked.loc[10, "general_alert_started"]


def test_network_rejects_duplicate_physical_station_rows() -> None:
    frame = _network_fixture({"A": 0, "B": 1, "C": 2})
    frame = pd.concat([frame, frame.iloc[[0]]], ignore_index=True)
    with pytest.raises(ValueError, match="duplicate"):
        compute_canonical_network_states(frame)
