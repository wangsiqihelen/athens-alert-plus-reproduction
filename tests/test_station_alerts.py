from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from glealert.station_alerts import compute_station_features


def station_frame(values: list[float | None], station: str = "TEST") -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": station,
            "timestamp_utc": pd.date_range(
                "2025-11-11T00:00:00Z", periods=len(values), freq="1min"
            ),
            "value": values,
        }
    )


def test_baseline_window_is_t_minus_65_through_t_minus_6() -> None:
    values = [100.0 + value for value in range(80)]
    values[60:] = [10_000.0] * 20

    features = compute_station_features(station_frame(values))
    row = features.iloc[65]

    assert row["baseline_mean"] == pytest.approx(np.mean(np.arange(100, 160)))
    assert row["baseline_std"] == pytest.approx(np.std(np.arange(100, 160), ddof=1))


def test_threshold_is_mean_plus_n_sigma_times_standard_deviation() -> None:
    values = [100.0 + value for value in range(80)]

    features = compute_station_features(
        station_frame(values), default_n_sigma=2.0
    )
    row = features.iloc[65]
    expected_mean = np.mean(np.arange(100, 160))
    expected_std = np.std(np.arange(100, 160), ddof=1)

    assert row["threshold"] == pytest.approx(expected_mean + 2.0 * expected_std)


def test_three_consecutive_exceedances_trigger_once_at_third_point() -> None:
    values = [100.0] * 75
    values[65:69] = [115.0, 115.0, 115.0, 115.0]

    features = compute_station_features(station_frame(values))

    assert features.loc[65:68, "consecutive_exceedances"].tolist() == [1, 2, 3, 4]
    assert features["station_alert_event"].sum() == 1
    assert bool(features.loc[67, "station_alert_event"])
    assert not bool(features.loc[68, "station_alert_event"])


def test_required_consecutive_exceedances_is_configurable() -> None:
    values = [100.0] * 72
    values[65:69] = [115.0, 115.0, 115.0, 115.0]

    features = compute_station_features(
        station_frame(values), consecutive_exceedances_required=4
    )

    assert features["station_alert_event_raw"].sum() == 1
    assert bool(features.loc[68, "station_alert_event_raw"])


def test_invalid_value_resets_consecutive_exceedances() -> None:
    values: list[float | None] = [100.0] * 76
    values[65:67] = [115.0, 115.0]
    values[67] = 0.0
    values[68:71] = [115.0, 115.0, 115.0]

    features = compute_station_features(station_frame(values))

    assert features.loc[65:70, "consecutive_exceedances"].tolist() == [1, 2, 0, 1, 2, 3]
    assert features["station_alert_event"].sum() == 1
    assert bool(features.loc[70, "station_alert_event"])


def test_insufficient_baseline_data_produces_no_threshold_or_exceedance() -> None:
    values: list[float | None] = [100.0] * 70
    values[10] = None
    values[65] = 115.0

    features = compute_station_features(station_frame(values))
    row = features.iloc[65]

    assert pd.isna(row["baseline_mean"])
    assert pd.isna(row["baseline_std"])
    assert pd.isna(row["threshold"])
    assert not bool(row["exceeds_threshold"])
    assert row["consecutive_exceedances"] == 0
    assert not bool(row["station_alert_event"])


def test_station_specific_n_sigma_overrides_default() -> None:
    values = [100.0 + value for value in range(80)]
    data = pd.concat(
        [station_frame(values, "A"), station_frame(values, "B")],
        ignore_index=True,
    )

    features = compute_station_features(
        data,
        station_n_sigma={"A": 1.0},
        default_n_sigma=3.0,
    )
    at_65 = features[features["timestamp_utc"] == pd.Timestamp("2025-11-11T01:05:00Z")]
    by_station = at_65.set_index("station")

    assert by_station.loc["A", "n_sigma"] == 1.0
    assert by_station.loc["B", "n_sigma"] == 3.0
    assert by_station.loc["A", "threshold"] < by_station.loc["B", "threshold"]


def test_nonpositive_values_are_removed_from_detector_value() -> None:
    features = compute_station_features(station_frame([100.0, 0.0, -2.0, 101.0]))

    assert features.loc[1:2, "detector_value"].isna().all()
    assert features.loc[1:2, "is_invalid_nonpositive"].all()
    assert features.loc[1:2, "is_invalid_for_detector"].all()
    assert features.loc[1:2, "invalid_reason"].tolist() == ["nonpositive", "nonpositive"]
    assert not bool(features.loc[0, "is_invalid_nonpositive"])


def test_invalid_values_do_not_enter_baseline_statistics() -> None:
    values = [100.0] * 70
    values[10] = 0.0

    features = compute_station_features(station_frame(values))
    row = features.iloc[65]

    assert pd.isna(row["baseline_mean"])
    assert pd.isna(row["baseline_std"])


def test_sustained_positive_rise_is_extreme_but_remains_valid() -> None:
    features = compute_station_features(
        station_frame([100.0, 130.0, 170.0, 220.0])
    )

    assert features.loc[1, "one_minute_pct_change"] == pytest.approx(30.0)
    assert features.loc[1:3, "is_extreme_one_minute_change"].all()
    assert not features.loc[1:3, "is_isolated_spike"].any()
    assert features.loc[1:3, "detector_value"].tolist() == [130.0, 170.0, 220.0]
    assert not features.loc[1:3, "is_invalid_for_detector"].any()


def test_isolated_positive_spike_with_immediate_return_is_invalid() -> None:
    values = [100.0] * 30
    values[10:13] = [100.0, 150.0, 102.0]
    features = compute_station_features(station_frame(values))

    assert bool(features.loc[11, "is_extreme_one_minute_change"])
    assert bool(features.loc[11, "is_isolated_spike"])
    assert bool(features.loc[11, "is_invalid_for_detector"])
    assert features.loc[11, "invalid_reason"] == "isolated_spike"
    assert pd.isna(features.loc[11, "detector_value"])
    assert features.loc[12, "detector_value"] == 102.0


def test_isolated_negative_dropout_with_immediate_recovery_is_invalid() -> None:
    values = [100.0] * 30
    values[10:13] = [100.0, 50.0, 98.0]
    features = compute_station_features(station_frame(values))

    assert features.loc[11, "one_minute_pct_change"] == pytest.approx(-50.0)
    assert bool(features.loc[11, "is_extreme_one_minute_change"])
    assert bool(features.loc[11, "is_isolated_spike"])
    assert pd.isna(features.loc[11, "detector_value"])
    assert features.loc[11, "invalid_reason"] == "isolated_spike"


def test_station_alert_cooldown_suppresses_repeated_raw_event() -> None:
    values = [100.0] * 100
    values[65:68] = [115.0, 115.0, 115.0]
    values[80:83] = [115.0, 115.0, 115.0]

    features = compute_station_features(
        station_frame(values), alert_cooldown_minutes=180
    )

    assert features["station_alert_event_raw"].sum() == 2
    assert features["station_alert_event"].sum() == 1
    assert bool(features.loc[67, "station_alert_event"])
    assert not bool(features.loc[82, "station_alert_event"])


def test_raw_original_value_is_preserved() -> None:
    values = [100.0, 0.0, 130.0, None, -5.0]

    features = compute_station_features(station_frame(values))

    assert features.loc[0, "value"] == 100.0
    assert features.loc[1, "value"] == 0.0
    assert features.loc[2, "value"] == 130.0
    assert pd.isna(features.loc[3, "value"])
    assert features.loc[4, "value"] == -5.0
