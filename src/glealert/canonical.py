from __future__ import annotations

import json
import math
from collections import deque
from dataclasses import dataclass, field

import numpy as np
import pandas as pd


STATION_STATE_COLUMNS = [
    "station",
    "timestamp_utc",
    "value",
    "canonical_value_valid",
    "baseline_valid_points",
    "baseline_mean",
    "baseline_std",
    "n_sigma",
    "threshold",
    "excess",
    "exceeds_threshold",
    "consecutive_exceedances",
    "station_level",
    "station_alert_active",
    "station_alert_started",
    "station_alert_ended",
    "station_alert_start_time",
    "station_alert_elapsed_minutes",
]

NETWORK_STATE_COLUMNS = [
    "timestamp_utc",
    "network_level",
    "active_alert_station_count",
    "active_alert_stations",
    "eligible_station_alert_count",
    "eligible_station_alert_stations",
    "general_alert_active",
    "general_alert_started",
    "general_alert_ended",
    "general_alert_time",
    "triggering_stations",
    "triggering_station_start_times",
]


@dataclass
class CanonicalStationRuntime:
    delay_values: deque[float] = field(default_factory=deque)
    baseline_values: deque[float] = field(default_factory=deque)
    baseline_sum: float = 0.0
    baseline_sum_squares: float = 0.0
    baseline_valid_points: int = 0
    consecutive_exceedances: int = 0
    alert_active: bool = False
    alert_start_time: pd.Timestamp | None = None
    alert_expires_at: pd.Timestamp | None = None
    last_timestamp: pd.Timestamp | None = None


@dataclass
class CanonicalNetworkRuntime:
    general_alert_active: bool = False
    general_alert_time: pd.Timestamp | None = None
    triggering_stations: tuple[str, ...] = ()
    triggering_start_times: tuple[pd.Timestamp, ...] = ()
    recent_station_starts: dict[str, pd.Timestamp] = field(default_factory=dict)
    last_timestamp: pd.Timestamp | None = None


def _complete_grid(frame: pd.DataFrame) -> pd.DataFrame:
    required = {"station", "timestamp_utc", "value"}
    if missing := required.difference(frame.columns):
        raise ValueError(f"Canonical input missing columns: {sorted(missing)}")
    data = frame.loc[:, ["station", "timestamp_utc", "value"]].copy()
    if data.empty:
        raise ValueError("Canonical input is empty")
    data["station"] = data["station"].astype("string").str.upper()
    data["timestamp_utc"] = pd.to_datetime(
        data["timestamp_utc"], utc=True, errors="raise"
    )
    data["value"] = pd.to_numeric(data["value"], errors="coerce").astype(
        "Float64"
    )
    if data[["station", "timestamp_utc"]].duplicated().any():
        raise ValueError("Canonical input contains duplicate station/timestamp rows")
    timestamps = pd.date_range(
        data["timestamp_utc"].min(),
        data["timestamp_utc"].max(),
        freq="1min",
        tz="UTC",
    )
    stations = sorted(data["station"].dropna().unique())
    index = pd.MultiIndex.from_product(
        [stations, timestamps], names=["station", "timestamp_utc"]
    )
    return (
        data.set_index(["station", "timestamp_utc"])[["value"]]
        .reindex(index)
        .reset_index()
        .sort_values(["station", "timestamp_utc"], ignore_index=True)
    )


def _valid_number(value: object) -> float:
    if pd.isna(value):
        return math.nan
    number = float(value)
    return number if math.isfinite(number) and number > 0 else math.nan


def _remove_baseline_value(state: CanonicalStationRuntime, value: float) -> None:
    if math.isfinite(value):
        state.baseline_sum -= value
        state.baseline_sum_squares -= value * value
        state.baseline_valid_points -= 1


def _add_baseline_value(
    state: CanonicalStationRuntime, value: float, baseline_minutes: int
) -> None:
    if len(state.baseline_values) >= baseline_minutes:
        _remove_baseline_value(state, state.baseline_values.popleft())
    state.baseline_values.append(value)
    if math.isfinite(value):
        state.baseline_sum += value
        state.baseline_sum_squares += value * value
        state.baseline_valid_points += 1


def _baseline_statistics(
    state: CanonicalStationRuntime,
    *,
    baseline_minutes: int,
    required_points: int,
    ddof: int,
) -> tuple[float, float]:
    if (
        len(state.baseline_values) < baseline_minutes
        or state.baseline_valid_points < required_points
        or state.baseline_valid_points <= ddof
    ):
        return math.nan, math.nan
    count = state.baseline_valid_points
    mean = state.baseline_sum / count
    numerator = state.baseline_sum_squares - count * mean * mean
    variance = max(0.0, numerator / (count - ddof))
    return mean, math.sqrt(variance)


def compute_canonical_station_states_with_runtime(
    frame: pd.DataFrame,
    *,
    station_n_sigma: dict[str, float],
    baseline_minutes: int = 60,
    baseline_delay_minutes: int = 5,
    baseline_required_points: int = 60,
    standard_deviation_ddof: int = 1,
    station_alert_consecutive_points: int = 3,
    station_alert_hold_minutes: int = 15,
    runtime_states: dict[str, CanonicalStationRuntime] | None = None,
) -> tuple[pd.DataFrame, dict[str, CanonicalStationRuntime]]:
    if baseline_minutes < 2:
        raise ValueError("baseline_minutes must be at least 2")
    if baseline_delay_minutes < 0:
        raise ValueError("baseline_delay_minutes must not be negative")
    if not 2 <= baseline_required_points <= baseline_minutes:
        raise ValueError("baseline_required_points must be within baseline window")
    if standard_deviation_ddof not in {0, 1}:
        raise ValueError("standard_deviation_ddof must be 0 or 1")
    if station_alert_consecutive_points < 1:
        raise ValueError("station_alert_consecutive_points must be positive")
    if station_alert_hold_minutes <= 0:
        raise ValueError("station_alert_hold_minutes must be positive")
    overrides = {str(key).upper(): float(value) for key, value in station_n_sigma.items()}
    if not overrides or any(value <= 0 for value in overrides.values()):
        raise ValueError("Every canonical station must have a positive n_sigma")

    data = _complete_grid(frame)
    states = runtime_states if runtime_states is not None else {}
    records: list[dict[str, object]] = []
    delay_length = baseline_delay_minutes + 1
    for station, station_rows in data.groupby("station", sort=True, observed=True):
        station_name = str(station)
        if station_name not in overrides:
            raise ValueError(f"Canonical n_sigma is missing for station {station_name}")
        state = states.setdefault(station_name, CanonicalStationRuntime())
        n_sigma = overrides[station_name]
        for row in station_rows.itertuples(index=False):
            timestamp = pd.Timestamp(row.timestamp_utc)
            if state.last_timestamp is not None:
                expected = state.last_timestamp + pd.Timedelta(minutes=1)
                if timestamp != expected:
                    raise ValueError(
                        f"Non-contiguous canonical stream for {station_name}: "
                        f"expected {expected}, got {timestamp}"
                    )
            detector_value = _valid_number(row.value)
            state.delay_values.append(detector_value)
            if len(state.delay_values) > delay_length:
                _add_baseline_value(
                    state, state.delay_values.popleft(), baseline_minutes
                )
            baseline_mean, baseline_std = _baseline_statistics(
                state,
                baseline_minutes=baseline_minutes,
                required_points=baseline_required_points,
                ddof=standard_deviation_ddof,
            )
            threshold = (
                baseline_mean + n_sigma * baseline_std
                if math.isfinite(baseline_mean) and math.isfinite(baseline_std)
                else math.nan
            )
            exceeds = bool(
                math.isfinite(detector_value)
                and math.isfinite(threshold)
                and detector_value > threshold
            )
            prior_active = state.alert_active
            started = False
            ended = False
            if prior_active:
                assert state.alert_start_time is not None
                assert state.alert_expires_at is not None
                if timestamp >= state.alert_expires_at:
                    state.alert_active = False
                    state.alert_start_time = None
                    state.alert_expires_at = None
                    state.consecutive_exceedances = 0
                    ended = True
                else:
                    state.consecutive_exceedances = (
                        state.consecutive_exceedances + 1 if exceeds else 0
                    )
            else:
                state.consecutive_exceedances = (
                    state.consecutive_exceedances + 1 if exceeds else 0
                )
                if (
                    state.consecutive_exceedances
                    >= station_alert_consecutive_points
                ):
                    state.alert_active = True
                    state.alert_start_time = timestamp
                    state.alert_expires_at = timestamp + pd.Timedelta(
                        minutes=station_alert_hold_minutes
                    )
                    started = True
            active_start = state.alert_start_time if state.alert_active else None
            elapsed = (
                int((timestamp - active_start) / pd.Timedelta(minutes=1))
                if active_start is not None
                else pd.NA
            )
            if state.alert_active:
                level = "alert"
            elif state.consecutive_exceedances == 2:
                level = "warning"
            elif state.consecutive_exceedances == 1:
                level = "watch"
            else:
                level = "quiet"
            records.append(
                {
                    "station": station_name,
                    "timestamp_utc": timestamp,
                    "value": row.value,
                    "canonical_value_valid": math.isfinite(detector_value),
                    "baseline_valid_points": state.baseline_valid_points,
                    "baseline_mean": baseline_mean,
                    "baseline_std": baseline_std,
                    "n_sigma": n_sigma,
                    "threshold": threshold,
                    "excess": (
                        detector_value - threshold
                        if math.isfinite(detector_value) and math.isfinite(threshold)
                        else math.nan
                    ),
                    "exceeds_threshold": exceeds,
                    "consecutive_exceedances": state.consecutive_exceedances,
                    "station_level": level,
                    "station_alert_active": state.alert_active,
                    "station_alert_started": started,
                    "station_alert_ended": ended,
                    "station_alert_start_time": active_start,
                    "station_alert_elapsed_minutes": elapsed,
                }
            )
            state.last_timestamp = timestamp
    result = pd.DataFrame.from_records(records, columns=STATION_STATE_COLUMNS)
    result["value"] = pd.to_numeric(result["value"], errors="coerce").astype("Float64")
    result["station_alert_start_time"] = pd.to_datetime(
        result["station_alert_start_time"], utc=True
    )
    result["station_alert_elapsed_minutes"] = result[
        "station_alert_elapsed_minutes"
    ].astype("Int64")
    return result.sort_values(["station", "timestamp_utc"], ignore_index=True), states


def compute_canonical_station_states(
    frame: pd.DataFrame,
    **kwargs: object,
) -> pd.DataFrame:
    result, _ = compute_canonical_station_states_with_runtime(frame, **kwargs)
    return result


def compute_canonical_station_states_chunked(
    frame: pd.DataFrame,
    *,
    chunk_minutes: int,
    **kwargs: object,
) -> pd.DataFrame:
    if chunk_minutes <= 0:
        raise ValueError("chunk_minutes must be positive")
    data = _complete_grid(frame)
    timestamps = data["timestamp_utc"].drop_duplicates().sort_values()
    states: dict[str, CanonicalStationRuntime] = {}
    outputs: list[pd.DataFrame] = []
    for index in range(0, len(timestamps), chunk_minutes):
        selected = set(timestamps.iloc[index : index + chunk_minutes])
        chunk = data[data["timestamp_utc"].isin(selected)]
        output, states = compute_canonical_station_states_with_runtime(
            chunk, runtime_states=states, **kwargs
        )
        outputs.append(output)
    return pd.concat(outputs, ignore_index=True).sort_values(
        ["station", "timestamp_utc"], ignore_index=True
    )


def _qualifying_active_group(
    active: pd.DataFrame,
    *,
    min_stations: int,
    window: pd.Timedelta,
) -> pd.DataFrame:
    if len(active) < min_stations:
        return active.iloc[0:0]
    ordered = active.sort_values(
        ["station_alert_start_time", "station"], ignore_index=True
    )
    candidates: list[pd.DataFrame] = []
    for index in range(0, len(ordered) - min_stations + 1):
        candidate = ordered.iloc[index : index + min_stations]
        span = (
            candidate["station_alert_start_time"].max()
            - candidate["station_alert_start_time"].min()
        )
        if span <= window:
            candidates.append(candidate)
    if not candidates:
        return ordered.iloc[0:0]
    candidates.sort(
        key=lambda rows: (
            rows["station_alert_start_time"].max(),
            tuple(rows["station"].astype(str)),
        )
    )
    return candidates[0]


def compute_canonical_network_states_with_runtime(
    station_states: pd.DataFrame,
    *,
    min_stations: int = 3,
    window_minutes: int = 15,
    runtime_state: CanonicalNetworkRuntime | None = None,
) -> tuple[pd.DataFrame, CanonicalNetworkRuntime]:
    required = {
        "station",
        "timestamp_utc",
        "station_alert_active",
        "station_alert_started",
        "station_alert_start_time",
    }
    if missing := required.difference(station_states.columns):
        raise ValueError(f"Station states missing columns: {sorted(missing)}")
    if min_stations < 2 or window_minutes <= 0:
        raise ValueError("Invalid canonical network parameters")
    data = station_states.loc[:, sorted(required)].copy()
    data["station"] = data["station"].astype("string").str.upper()
    data["timestamp_utc"] = pd.to_datetime(data["timestamp_utc"], utc=True)
    data["station_alert_start_time"] = pd.to_datetime(
        data["station_alert_start_time"], utc=True
    )
    if data[["station", "timestamp_utc"]].duplicated().any():
        raise ValueError("Station states contain duplicate station/timestamp rows")
    runtime = runtime_state or CanonicalNetworkRuntime()
    duration = pd.Timedelta(minutes=window_minutes)
    records: list[dict[str, object]] = []
    for timestamp, rows in data.groupby("timestamp_utc", sort=True, observed=True):
        current_time = pd.Timestamp(timestamp)
        if runtime.last_timestamp is not None:
            expected = runtime.last_timestamp + pd.Timedelta(minutes=1)
            if current_time != expected:
                raise ValueError(
                    f"Non-contiguous canonical network stream: expected {expected}, got {current_time}"
                )
        active = rows[
            rows["station_alert_active"].astype(bool)
            & rows["station_alert_start_time"].notna()
        ].drop_duplicates("station")
        active = active.sort_values("station", ignore_index=True)

        newly_started = rows[
            rows["station_alert_started"].astype(bool)
            & rows["station_alert_start_time"].notna()
        ].drop_duplicates("station")
        for start in newly_started.itertuples(index=False):
            runtime.recent_station_starts[str(start.station)] = pd.Timestamp(
                start.station_alert_start_time
            )
        window_start = current_time - duration
        runtime.recent_station_starts = {
            station: start
            for station, start in runtime.recent_station_starts.items()
            if start >= window_start
        }
        eligible = pd.DataFrame.from_records(
            [
                {
                    "station": station,
                    "station_alert_start_time": start,
                }
                for station, start in runtime.recent_station_starts.items()
            ],
            columns=["station", "station_alert_start_time"],
        ).sort_values("station", ignore_index=True)
        qualifying = _qualifying_active_group(
            eligible, min_stations=min_stations, window=duration
        )
        condition = len(qualifying) >= min_stations
        prior_active = runtime.general_alert_active
        started = condition and not prior_active
        ended = prior_active and not condition
        runtime.general_alert_active = condition
        if started:
            runtime.general_alert_time = current_time
            runtime.triggering_stations = tuple(
                qualifying.sort_values(
                    ["station_alert_start_time", "station"]
                )["station"].astype(str)
            )
            starts = qualifying.set_index("station")["station_alert_start_time"]
            runtime.triggering_start_times = tuple(
                pd.Timestamp(starts[station]) for station in runtime.triggering_stations
            )
        if condition:
            network_level = "alert"
        elif len(eligible) >= 2:
            network_level = "warning"
        elif len(eligible) == 1:
            network_level = "watch"
        else:
            network_level = "quiet"
        records.append(
            {
                "timestamp_utc": current_time,
                "network_level": network_level,
                "active_alert_station_count": len(active),
                "active_alert_stations": json.dumps(
                    active["station"].astype(str).tolist(), separators=(",", ":")
                ),
                "eligible_station_alert_count": len(eligible),
                "eligible_station_alert_stations": json.dumps(
                    eligible["station"].astype(str).tolist(), separators=(",", ":")
                ),
                "general_alert_active": condition,
                "general_alert_started": started,
                "general_alert_ended": ended,
                "general_alert_time": (
                    runtime.general_alert_time if condition else pd.NaT
                ),
                "triggering_stations": json.dumps(
                    list(runtime.triggering_stations) if condition else [],
                    separators=(",", ":"),
                ),
                "triggering_station_start_times": json.dumps(
                    [timestamp.isoformat() for timestamp in runtime.triggering_start_times]
                    if condition
                    else [],
                    separators=(",", ":"),
                ),
            }
        )
        if ended:
            runtime.general_alert_time = None
            runtime.triggering_stations = ()
            runtime.triggering_start_times = ()
        runtime.last_timestamp = current_time
    result = pd.DataFrame.from_records(records, columns=NETWORK_STATE_COLUMNS)
    result["general_alert_time"] = pd.to_datetime(result["general_alert_time"], utc=True)
    return result, runtime


def compute_canonical_network_states(
    station_states: pd.DataFrame,
    **kwargs: object,
) -> pd.DataFrame:
    result, _ = compute_canonical_network_states_with_runtime(
        station_states, **kwargs
    )
    return result


def station_alert_intervals(station_states: pd.DataFrame) -> pd.DataFrame:
    records: list[dict[str, object]] = []
    for station, rows in station_states.groupby("station", sort=True, observed=True):
        active_start: pd.Timestamp | None = None
        for row in rows.sort_values("timestamp_utc").itertuples(index=False):
            if row.station_alert_started:
                active_start = pd.Timestamp(row.timestamp_utc)
            if row.station_alert_ended and active_start is not None:
                end = pd.Timestamp(row.timestamp_utc)
                records.append(
                    {
                        "station": station,
                        "start_utc": active_start,
                        "end_utc_exclusive": end,
                        "duration_minutes": int(
                            (end - active_start) / pd.Timedelta(minutes=1)
                        ),
                    }
                )
                active_start = None
        if active_start is not None:
            end = pd.Timestamp(rows["timestamp_utc"].max()) + pd.Timedelta(minutes=1)
            records.append(
                {
                    "station": station,
                    "start_utc": active_start,
                    "end_utc_exclusive": end,
                    "duration_minutes": int(
                        (end - active_start) / pd.Timedelta(minutes=1)
                    ),
                }
            )
    return pd.DataFrame.from_records(
        records,
        columns=["station", "start_utc", "end_utc_exclusive", "duration_minutes"],
    )


def general_alert_events(network_states: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "general_alert_time",
        "triggering_stations",
        "triggering_station_start_times",
        "active_alert_station_count",
    ]
    events = network_states[network_states["general_alert_started"]].copy()
    if events.empty:
        return pd.DataFrame(columns=columns)
    events["general_alert_time"] = events["timestamp_utc"]
    return events.loc[:, columns].reset_index(drop=True)
