from datetime import datetime, timedelta, timezone
import hashlib

import pandas as pd
import pytest

from glealert.nmdb_parse import (
    normalize_station_time,
    parse_nmdb_ascii,
    parse_nmdb_response_metadata,
    write_station_time_table,
)


MULTI_STATION_ASCII = """#_____________ QUERY RESULTS SUMMARY
# STATION: OULU, APTY, SOPO
                       OULU    APTY    SOPO
2025-11-11 06:00:00; 92.106;148.474;236.200
2025-11-11 06:01:00; null;;bad
2025-11-11 06:03:00; 95.074;145.913;-999
"""


def test_parser_uses_response_station_order_and_marks_bad_values_missing() -> None:
    parsed = parse_nmdb_ascii(MULTI_STATION_ASCII, ["OULU", "SOPO", "APTY"])

    at_minute_one = parsed[parsed["timestamp_utc"] == "2025-11-11 06:01:00+00:00"]
    assert at_minute_one["station"].tolist() == ["APTY", "OULU", "SOPO"]
    assert at_minute_one["value"].isna().all()
    apathy_first = parsed.loc[
        (parsed["station"] == "APTY")
        & (parsed["timestamp_utc"] == "2025-11-11 06:00:00+00:00"),
        "value",
    ].item()
    assert apathy_first == 148.474


def test_parser_supports_single_station_nmdb_header() -> None:
    text = """# STATION: OULU
  start_date_time   RCORR_E
2025-11-11 06:00:00; 92.106
"""

    parsed = parse_nmdb_ascii(text, ["OULU"])

    assert parsed.to_dict("records") == [
        {
            "station": "OULU",
            "timestamp_utc": pd.Timestamp("2025-11-11 06:00:00Z"),
            "value": 92.106,
        }
    ]


def test_normalization_creates_exact_one_minute_cadence() -> None:
    parsed = parse_nmdb_ascii(MULTI_STATION_ASCII, ["OULU", "SOPO", "APTY"])
    start = datetime(2025, 11, 11, 6, 0, tzinfo=timezone.utc)
    end = datetime(2025, 11, 11, 6, 4, tzinfo=timezone.utc)

    normalized = normalize_station_time(
        parsed,
        ["OULU", "SOPO", "APTY"],
        start,
        end,
        source_table="revori",
        source_dtype="corr_for_efficiency",
        retrieved_at_utc=datetime(2026, 1, 1, tzinfo=timezone.utc),
        raw_file="raw.txt",
    )

    assert len(normalized) == 12
    for _, station_rows in normalized.groupby("station"):
        timestamps = station_rows["timestamp_utc"].sort_values()
        assert timestamps.iloc[0] == pd.Timestamp(start)
        assert timestamps.iloc[-1] == pd.Timestamp(end - timedelta(minutes=1))
        assert timestamps.diff().dropna().eq(pd.Timedelta(minutes=1)).all()


def test_normalization_preserves_and_exposes_missing_data() -> None:
    parsed = parse_nmdb_ascii(MULTI_STATION_ASCII, ["OULU", "SOPO", "APTY"])
    normalized = normalize_station_time(
        parsed,
        ["OULU", "SOPO", "APTY", "ATHN"],
        datetime(2025, 11, 11, 6, 0, tzinfo=timezone.utc),
        datetime(2025, 11, 11, 6, 4, tzinfo=timezone.utc),
        source_table="revori",
        source_dtype="corr_for_efficiency",
        retrieved_at_utc=datetime(2026, 1, 1, tzinfo=timezone.utc),
        raw_file="raw.txt",
    )

    missing_timestamp = normalized[
        (normalized["station"] == "OULU")
        & (normalized["timestamp_utc"] == "2025-11-11 06:02:00+00:00")
    ].iloc[0]
    assert pd.isna(missing_timestamp["value"])
    assert bool(missing_timestamp["is_missing"])
    assert not bool(missing_timestamp["valid_for_baseline"])
    assert not bool(missing_timestamp["valid_for_current"])

    unavailable_station = normalized[normalized["station"] == "ATHN"]
    assert unavailable_station["value"].isna().all()
    assert unavailable_station["is_missing"].all()


def test_station_time_table_round_trips_as_parquet(tmp_path) -> None:
    parsed = parse_nmdb_ascii(MULTI_STATION_ASCII, ["OULU", "SOPO", "APTY"])
    normalized = normalize_station_time(
        parsed,
        ["OULU"],
        datetime(2025, 11, 11, 6, 0, tzinfo=timezone.utc),
        datetime(2025, 11, 11, 6, 4, tzinfo=timezone.utc),
        source_table="revori",
        source_dtype="corr_for_efficiency",
        retrieved_at_utc=datetime(2026, 1, 1, tzinfo=timezone.utc),
        raw_file="raw.txt",
    )

    output = write_station_time_table(normalized, tmp_path / "station_time.parquet")
    restored = pd.read_parquet(output)

    assert len(restored) == 4
    assert str(restored["timestamp_utc"].dt.tz) == "UTC"
    assert restored["value"].isna().sum() == 2
    assert restored.columns.tolist() == [
        "station",
        "timestamp_utc",
        "value",
        "is_missing",
        "valid_for_baseline",
        "valid_for_current",
        "source_table",
        "source_dtype",
        "original_resolution",
        "arrival_time_utc",
        "retrieved_at_utc",
        "raw_file",
        "raw_sha256",
    ]

    second = write_station_time_table(normalized, tmp_path / "station_time_again.parquet")
    assert hashlib.sha256(output.read_bytes()).hexdigest() == hashlib.sha256(
        second.read_bytes()
    ).hexdigest()


def test_nmdb_response_metadata_is_strictly_validated() -> None:
    text = """# NMDB TABLE: Revised original
# DATA TYPE: corr_for_efficiency
# AVERAGING: No
# ORIGINAL RES: 1 min
# STATION: OULU
  start_date_time   RCORR_E
2025-11-11 06:00:00; 92.106
"""

    metadata = parse_nmdb_response_metadata(
        text, expected_table="revori", expected_dtype="corr_for_efficiency"
    )

    assert metadata.table == "revised original"
    assert metadata.maximum_resolution_minutes == 1.0


def test_nmdb_response_metadata_rejects_averaging_and_wrong_table() -> None:
    averaged = """# NMDB TABLE: Revised original
# DATA TYPE: corr_for_efficiency
# AVERAGING: 5 min
# ORIGINAL RES: 1 min
"""
    wrong_table = averaged.replace("Revised original", "Original").replace(
        "5 min", "No"
    )

    with pytest.raises(ValueError, match="averaged"):
        parse_nmdb_response_metadata(
            averaged, expected_table="revori", expected_dtype="corr_for_efficiency"
        )
    with pytest.raises(ValueError, match="table mismatch"):
        parse_nmdb_response_metadata(
            wrong_table,
            expected_table="revori",
            expected_dtype="corr_for_efficiency",
        )
