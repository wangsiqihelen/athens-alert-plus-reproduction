from __future__ import annotations

import pandas as pd

from glealert.sensitivity_interpretation import (
    select_least_permissive_detecting_cases,
)


def test_selects_each_minimally_relaxed_detection_route() -> None:
    rows = []
    for consecutive, network, cooldown in [
        (2, 3, 180),
        (2, 3, 360),
        (3, 2, 360),
        (2, 2, 360),
    ]:
        rows.append(
            {
                "consecutive_exceedances": consecutive,
                "network_station_threshold": network,
                "station_cooldown_minutes": cooldown,
                "include_degraded_stations": False,
                "qc_filtering": True,
                "detects_general_alert": True,
                "general_alert_time": "2024-01-01T00:00:00+00:00",
            }
        )

    selected = select_least_permissive_detecting_cases(pd.DataFrame(rows))

    assert selected[
        ["consecutive_exceedances", "network_station_threshold"]
    ].to_records(index=False).tolist() == [(2, 3), (3, 2)]
    assert selected["station_cooldown_minutes"].tolist() == [360, 360]
