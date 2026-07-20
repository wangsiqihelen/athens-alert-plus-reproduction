from __future__ import annotations

import json

import pandas as pd

from glealert.network_alerts import compute_network_alerts


START = pd.Timestamp("2025-11-11T10:00:00Z")


def summary(statuses: dict[str, str]) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": list(statuses),
            "quality_status": list(statuses.values()),
        }
    )


def events(rows: list[tuple[str, int]], *, cleaned: bool = True) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": [station for station, _ in rows],
            "timestamp_utc": [START + pd.Timedelta(minutes=minute) for _, minute in rows],
            "station_alert_event": cleaned,
        }
    )


def test_three_usable_stations_trigger_at_third_station_time() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable", "C": "usable"}),
        events([("A", 0), ("B", 5), ("C", 10)]),
    )

    assert len(alerts) == 1
    alert = alerts.iloc[0]
    assert alert["general_alert_time"] == "2025-11-11T10:10:00+00:00"
    assert json.loads(alert["triggering_stations"]) == ["A", "B", "C"]


def test_two_stations_do_not_trigger() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable"}),
        events([("A", 0), ("B", 5)]),
    )

    assert alerts.empty


def test_three_stations_spread_over_more_than_window_do_not_trigger() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable", "C": "usable"}),
        events([("A", 0), ("B", 8), ("C", 16)]),
    )

    assert alerts.empty


def test_excluded_station_does_not_count() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable", "X": "exclude"}),
        events([("A", 0), ("B", 5), ("X", 6)]),
    )

    assert alerts.empty


def test_degraded_station_does_not_count() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable", "D": "degraded"}),
        events([("A", 0), ("B", 5), ("D", 6)]),
    )

    assert alerts.empty


def test_repeated_station_rows_do_not_count_twice() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable"}),
        events([("A", 0), ("A", 1), ("B", 2)]),
    )

    assert alerts.empty


def test_more_than_three_records_earliest_subset_and_total_window_count() -> None:
    alerts = compute_network_alerts(
        summary(
            {
                "A": "usable",
                "B": "usable",
                "C": "usable",
                "D": "usable",
                "X": "exclude",
            }
        ),
        events([("A", 0), ("B", 5), ("C", 10), ("D", 12), ("X", 13)]),
    )

    alert = alerts.iloc[0]
    assert json.loads(alert["triggering_stations"]) == ["A", "B", "C"]
    assert alert["general_alert_time"] == "2025-11-11T10:10:00+00:00"
    assert alert["num_usable_station_alerts_in_window"] == 4
    all_usable = json.loads(alert["all_usable_station_alerts_in_window"])
    assert [row["station"] for row in all_usable] == ["A", "B", "C", "D"]
    ignored = json.loads(alert["excluded_station_alerts_ignored"])
    assert ignored == [
        {
            "station": "X",
            "timestamp": "2025-11-11T10:13:00+00:00",
            "quality_status": "exclude",
        }
    ]


def test_only_earliest_qualifying_window_is_emitted() -> None:
    statuses = {station: "usable" for station in ["A", "B", "C", "D", "E", "F"]}
    alerts = compute_network_alerts(
        summary(statuses),
        events(
            [
                ("A", 0),
                ("B", 1),
                ("C", 2),
                ("D", 30),
                ("E", 31),
                ("F", 32),
            ]
        ),
    )

    assert len(alerts) == 1
    assert json.loads(alerts.iloc[0]["triggering_stations"]) == ["A", "B", "C"]
    assert alerts.iloc[0]["network_mode"] == "single_event"
    assert alerts.iloc[0]["episode_id"] == "EP-0001"
    assert alerts.iloc[0]["suppressed_duplicate_windows"] == 0


def test_continuous_benchmark_emits_clusters_separated_by_cooldown() -> None:
    statuses = {station: "usable" for station in ["A", "B", "C", "D", "E", "F"]}
    alerts = compute_network_alerts(
        summary(statuses),
        events(
            [
                ("A", 0),
                ("B", 1),
                ("C", 2),
                ("D", 400),
                ("E", 401),
                ("F", 402),
            ]
        ),
        network_mode="continuous_benchmark",
        network_cooldown_minutes=360,
    )

    assert len(alerts) == 2
    assert alerts["episode_id"].tolist() == ["EP-0001", "EP-0002"]
    assert alerts["general_alert_time"].tolist() == [
        "2025-11-11T10:02:00+00:00",
        "2025-11-11T16:42:00+00:00",
    ]


def test_continuous_benchmark_suppresses_clusters_inside_cooldown() -> None:
    statuses = {station: "usable" for station in ["A", "B", "C", "D", "E", "F"]}
    alerts = compute_network_alerts(
        summary(statuses),
        events(
            [
                ("A", 0),
                ("B", 1),
                ("C", 2),
                ("D", 30),
                ("E", 31),
                ("F", 32),
            ]
        ),
        network_mode="continuous_benchmark",
        network_cooldown_minutes=360,
    )

    assert len(alerts) == 1
    assert alerts.iloc[0]["suppressed_duplicate_windows"] == 1


def test_sensitivity_can_include_degraded_stations() -> None:
    alerts = compute_network_alerts(
        summary({"A": "usable", "B": "usable", "D": "degraded"}),
        events([("A", 0), ("B", 5), ("D", 6)]),
        include_degraded=True,
    )

    assert len(alerts) == 1
    assert json.loads(alerts.iloc[0]["triggering_stations"]) == ["A", "B", "D"]


def test_sensitivity_can_emit_additional_non_overlapping_windows() -> None:
    statuses = {station: "usable" for station in ["A", "B", "C", "D", "E", "F"]}
    alerts = compute_network_alerts(
        summary(statuses),
        events(
            [
                ("A", 0),
                ("B", 1),
                ("C", 2),
                ("D", 30),
                ("E", 31),
                ("F", 32),
            ]
        ),
        emit_all=True,
    )

    assert len(alerts) == 2
    assert alerts["general_alert_time"].tolist() == [
        "2025-11-11T10:02:00+00:00",
        "2025-11-11T10:32:00+00:00",
    ]
