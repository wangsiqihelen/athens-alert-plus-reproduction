from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import pandas as pd


DATA_LINE = re.compile(r"^\s*\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}\s*;")
MISSING_VALUES = {"", "null", "nan", "na", "n/a", "none", "-999", "-999.0"}


@dataclass(frozen=True)
class NMDBResponseMetadata:
    table: str
    dtype: str
    averaging: str
    original_resolution: str
    maximum_resolution_minutes: float


def _summary_value(text: str, label: str) -> str:
    match = re.search(rf"^#\s*{re.escape(label)}:\s*(.+?)\s*$", text, re.MULTILINE)
    if not match:
        raise ValueError(f"NMDB response is missing {label!r} metadata")
    return match.group(1).strip()


def parse_nmdb_response_metadata(
    text: str,
    *,
    expected_table: str | None = None,
    expected_dtype: str | None = None,
    require_unaveraged_one_minute: bool = True,
) -> NMDBResponseMetadata:
    table = _summary_value(text, "NMDB TABLE").lower()
    dtype = _summary_value(text, "DATA TYPE").lower()
    averaging = _summary_value(text, "AVERAGING")
    resolution = _summary_value(text, "ORIGINAL RES")
    values = [float(value) for value in re.findall(r"([0-9]+(?:\.[0-9]+)?)\s*min", resolution)]
    if not values:
        raise ValueError(f"Could not parse NMDB original resolution: {resolution}")
    maximum_resolution = max(values)
    expected_table_label = {
        "revori": "revised original",
        "ori": "original",
        "1h": "1 hour validated",
    }.get(str(expected_table).lower(), str(expected_table).lower())
    if expected_table is not None and table != expected_table_label:
        raise ValueError(
            f"NMDB table mismatch: expected {expected_table_label!r}, got {table!r}"
        )
    if expected_dtype is not None and dtype != expected_dtype.lower():
        raise ValueError(
            f"NMDB dtype mismatch: expected {expected_dtype!r}, got {dtype!r}"
        )
    if require_unaveraged_one_minute:
        if averaging.lower() != "no":
            raise ValueError(f"NMDB response was averaged: {averaging}")
        if maximum_resolution > 1.0:
            raise ValueError(
                f"NMDB response resolution exceeds one minute: {resolution}"
            )
    return NMDBResponseMetadata(
        table=table,
        dtype=dtype,
        averaging=averaging,
        original_resolution=resolution,
        maximum_resolution_minutes=maximum_resolution,
    )


def _station_columns(lines: list[str], first_data_index: int, requested: tuple[str, ...]) -> tuple[str, ...]:
    requested_lookup = {station.upper() for station in requested}
    for line in reversed(lines[:first_data_index]):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        detected = tuple(token.upper() for token in stripped.split() if token.upper() in requested_lookup)
        if detected:
            return detected
    if len(requested) == 1:
        return (requested[0].upper(),)
    raise ValueError("Could not detect station columns in NMDB ASCII response")


def parse_nmdb_ascii(text: str, requested_stations: tuple[str, ...] | list[str]) -> pd.DataFrame:
    """Parse NEST ASCII into station/timestamp/value long form."""
    requested = tuple(station.upper() for station in requested_stations)
    lines = text.splitlines()
    first_data_index = next((index for index, line in enumerate(lines) if DATA_LINE.match(line)), None)
    if first_data_index is None:
        raise ValueError("No timestamped rows found in NMDB ASCII response")
    stations = _station_columns(lines, first_data_index, requested)

    records: list[dict[str, object]] = []
    for line in lines[first_data_index:]:
        if not DATA_LINE.match(line):
            continue
        fields = [field.strip() for field in line.split(";")]
        timestamp = pd.to_datetime(fields[0], utc=True, errors="coerce")
        if pd.isna(timestamp):
            continue
        for index, station in enumerate(stations, start=1):
            raw_value = fields[index] if index < len(fields) else ""
            value = pd.NA
            if raw_value.lower() not in MISSING_VALUES:
                value = pd.to_numeric(raw_value, errors="coerce")
                if pd.isna(value):
                    value = pd.NA
            records.append({"station": station, "timestamp_utc": timestamp, "value": value})

    frame = pd.DataFrame.from_records(records, columns=["station", "timestamp_utc", "value"])
    frame["station"] = frame["station"].astype("string")
    frame["timestamp_utc"] = pd.to_datetime(frame["timestamp_utc"], utc=True)
    frame["value"] = pd.to_numeric(frame["value"], errors="coerce").astype("Float64")
    return frame.sort_values(["station", "timestamp_utc"], ignore_index=True)


def normalize_station_time(
    parsed: pd.DataFrame,
    stations: tuple[str, ...] | list[str],
    start_utc: datetime,
    end_utc_exclusive: datetime,
    *,
    source_table: str,
    source_dtype: str,
    retrieved_at_utc: datetime,
    raw_file: str | Path,
    raw_sha256: str = "",
    original_resolution: str = "unknown",
) -> pd.DataFrame:
    """Create a complete one-minute UTC grid without filling missing values."""
    timestamps = pd.date_range(start_utc, end_utc_exclusive, freq="1min", inclusive="left", tz="UTC")
    index = pd.MultiIndex.from_product(
        [tuple(station.upper() for station in stations), timestamps],
        names=["station", "timestamp_utc"],
    )
    values = parsed.set_index(["station", "timestamp_utc"])[["value"]]
    if values.index.has_duplicates:
        raise ValueError("Duplicate station/timestamp rows in parsed NMDB data")
    normalized = values.reindex(index).reset_index()
    normalized["station"] = normalized["station"].astype("string")
    normalized["value"] = normalized["value"].astype("Float64")
    normalized["is_missing"] = normalized["value"].isna()
    normalized["valid_for_baseline"] = ~normalized["is_missing"]
    normalized["valid_for_current"] = ~normalized["is_missing"]
    normalized["source_table"] = source_table
    normalized["source_dtype"] = source_dtype
    normalized["original_resolution"] = original_resolution
    normalized["arrival_time_utc"] = pd.Series(
        pd.NaT, index=normalized.index, dtype="datetime64[ns, UTC]"
    )
    normalized["retrieved_at_utc"] = pd.Timestamp(retrieved_at_utc).tz_convert("UTC")
    normalized["raw_file"] = str(raw_file)
    normalized["raw_sha256"] = raw_sha256
    return normalized


def write_station_time_table(frame: pd.DataFrame, output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(path, index=False)
    return path
