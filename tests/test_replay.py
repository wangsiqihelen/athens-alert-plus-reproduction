from __future__ import annotations

from pathlib import Path

import pandas as pd
import pandas.testing as pdt

from glealert.canonical import compute_canonical_station_states
from glealert.replay import replay_arrival_stream


ROOT = Path(__file__).resolve().parents[1]


def _replay_fixture(late: bool) -> pd.DataFrame:
    timestamps = pd.date_range("2025-01-01", periods=10, freq="1min", tz="UTC")
    arrivals = list(timestamps)
    if late:
        arrivals[7:] = [timestamps[9] + pd.Timedelta(minutes=3)] * 3
    return pd.DataFrame(
        {
            "station": "TEST",
            "timestamp_utc": timestamps,
            "arrival_time_utc": arrivals,
            "value": [99.0, 101.0, 99.0, 101.0, 100.0, 100.0, 100.0, 110.0, 110.0, 110.0],
        }
    )


def _run(frame: pd.DataFrame, n: int):
    return replay_arrival_stream(
        frame,
        station_n_sigma={"TEST": 2.0},
        go_back_n_minutes=n,
        baseline_minutes=4,
        baseline_delay_minutes=3,
        baseline_required_points=4,
    )


def test_sequential_arrival_replay_matches_offline_station_states() -> None:
    frame = _replay_fixture(late=False)
    replay = _run(frame, 0)
    offline = compute_canonical_station_states(
        frame,
        station_n_sigma={"TEST": 2.0},
        baseline_minutes=4,
        baseline_delay_minutes=3,
        baseline_required_points=4,
    )
    pdt.assert_frame_equal(replay.station_states, offline)
    event = replay.events[replay.events["event_type"].eq("station_alert")].iloc[0]
    assert event["server_issue_time"] == event["station_event_time"]


def test_go_back_n_discovers_late_historical_alert_only_when_large_enough() -> None:
    without = _run(_replay_fixture(late=True), 0)
    too_small = _run(_replay_fixture(late=True), 2)
    enough = _run(_replay_fixture(late=True), 3)

    assert without.events.empty
    assert too_small.events.empty
    assert len(enough.events) == 1
    event = enough.events.iloc[0]
    assert event["station_event_time"] == pd.Timestamp("2025-01-01T00:09:00Z")
    assert event["server_issue_time"] == pd.Timestamp("2025-01-01T00:12:00Z")
    assert event["data_latency_minutes"] == 3.0


def test_duplicate_arrival_is_idempotent() -> None:
    frame = _replay_fixture(late=False)
    duplicated = pd.concat([frame, frame.iloc[[9]]], ignore_index=True)
    assert len(_run(duplicated, 0).events) == len(_run(frame, 0).events)


def test_oulu_table2_style_fixture_matches_0207_vs_0210_behavior() -> None:
    baseline_times = pd.date_range("2012-05-17T01:55:00Z", periods=7, freq="1min")
    late_times = pd.date_range("2012-05-17T02:02:00Z", periods=3, freq="1min")
    quiet_times = pd.date_range("2012-05-17T02:05:00Z", periods=3, freq="1min")
    later_times = pd.date_range("2012-05-17T02:08:00Z", periods=3, freq="1min")
    frame = pd.DataFrame(
        {
            "station": "OULU",
            "timestamp_utc": (
                list(baseline_times)
                + list(late_times)
                + list(quiet_times)
                + list(later_times)
            ),
            "arrival_time_utc": (
                list(baseline_times)
                + [pd.Timestamp("2012-05-17T02:07:00Z")] * 3
                + list(quiet_times)
                + list(later_times)
            ),
            "value": (
                [99.0, 101.0, 99.0, 101.0, 100.0, 100.0, 100.0]
                + [110.0] * 3
                + [100.0] * 3
                + [200.0] * 3
            ),
        }
    )
    kwargs = dict(
        station_n_sigma={"OULU": 2.0},
        baseline_minutes=4,
        baseline_delay_minutes=3,
        baseline_required_points=4,
    )

    without = replay_arrival_stream(frame, go_back_n_minutes=0, **kwargs)
    with_go_back = replay_arrival_stream(frame, go_back_n_minutes=3, **kwargs)

    # With the canonical 15-minute Station Alert hold, the delayed 02:04 event
    # suppresses a second start at 02:10. A replay with no look-back therefore
    # cannot issue either event; this phase does not claim real-time fidelity.
    assert without.events.empty
    assert with_go_back.events.iloc[0]["server_issue_time"] == pd.Timestamp(
        "2012-05-17T02:07:00Z"
    )
    assert (
        with_go_back.events["server_issue_time"]
        >= with_go_back.events["station_event_time"]
    ).all()


def test_published_gle71_oulu_table2_fixture_is_pinned() -> None:
    table = pd.read_csv(ROOT / "tests" / "fixtures" / "gle71_oulu_table2.csv")
    table["server_time_utc"] = pd.to_datetime(table["server_time_utc"], utc=True)
    old_level = pd.to_numeric(table["station_alert_level"], errors="coerce")
    plus_level = pd.to_numeric(table["station_alert_plus_level"], errors="coerce")

    assert table.loc[old_level.ge(3), "server_time_utc"].iloc[0] == pd.Timestamp(
        "2012-05-17T02:10:22Z"
    )
    assert table.loc[plus_level.ge(3), "server_time_utc"].iloc[0] == pd.Timestamp(
        "2012-05-17T02:07:22Z"
    )
