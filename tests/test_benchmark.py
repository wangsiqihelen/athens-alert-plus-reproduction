import json
import hashlib
from pathlib import Path

import pandas as pd
import pandas.testing as pdt
import pyarrow as pa
import pyarrow.parquet as pq

from glealert.alert_plus_config import load_alert_plus_config, load_alert_plus_events
from glealert.benchmark import (
    assign_operational_fp_episodes,
    classify_alert_times,
    clean_verified_raw_responses,
    run_continuous_benchmark_from_chunks,
)
from glealert.canonical import (
    compute_canonical_network_states,
    compute_canonical_station_states,
)


ROOT = Path(__file__).resolve().parents[1]


def test_continuous_chunks_match_one_shot_and_keep_false_alert_evidence(tmp_path) -> None:
    timestamps = pd.date_range("2025-01-01", periods=72, freq="1min", tz="UTC")
    records = []
    for station in ["FSMT", "INVK", "OULU"]:
        values = [99.0, 101.0] * 30 + [100.0] * 5 + [110.0] * 7
        records.extend(
            {
                "station": station,
                "timestamp_utc": timestamp,
                "value": value,
            }
            for timestamp, value in zip(timestamps, values, strict=True)
        )
    frame = pd.DataFrame(records)
    first = tmp_path / "first.parquet"
    second = tmp_path / "second.parquet"
    frame[frame["timestamp_utc"] <= timestamps[49]].to_parquet(first, index=False)
    frame[frame["timestamp_utc"] >= timestamps[45]].to_parquet(second, index=False)

    result = run_continuous_benchmark_from_chunks(
        ROOT / "config" / "alert_plus_2014.yaml",
        [first, second],
        tmp_path / "output",
        store_station_states="all",
    )
    chunked_station = pd.read_parquet(tmp_path / "output" / "station_states.parquet")
    chunked_network = pd.read_parquet(tmp_path / "output" / "network_states.parquet")
    station_schema = pq.read_schema(tmp_path / "output" / "station_states.parquet")
    assert station_schema.field("station_alert_start_time").type == pa.timestamp(
        "us", tz="UTC"
    )
    one_station = compute_canonical_station_states(
        frame, station_n_sigma={"FSMT": 2.0, "INVK": 2.0, "OULU": 2.0}
    )
    one_network = compute_canonical_network_states(one_station)
    for column in ("timestamp_utc", "station_alert_start_time"):
        one_station[column] = one_station[column].astype("datetime64[us, UTC]")
    for column in ("timestamp_utc", "general_alert_time"):
        one_network[column] = one_network[column].astype("datetime64[us, UTC]")

    chunked_station = chunked_station.sort_values(
        ["station", "timestamp_utc"], ignore_index=True
    )
    pdt.assert_frame_equal(chunked_station, one_station)
    pdt.assert_frame_equal(chunked_network, one_network)
    events = pd.read_csv(result.summary_csv)
    evidence = pd.read_csv(tmp_path / "output" / "false_alert_evidence.csv")
    assert events["classification"].tolist() == ["false_alert"]
    assert set(evidence["station"]) == {"FSMT", "INVK", "OULU"}
    metrics = json.loads((tmp_path / "output" / "confusion_metrics.json").read_text())
    assert metrics["tp"] == 0
    assert metrics["fn"] == 0
    assert metrics["raw_fp_count"] == 1
    assert metrics["operational_fp_episode_count"] == 1
    assert metrics["available_station_count"] == 3
    assert metrics["station_minute_coverage"] == 3 / 40
    assert metrics["tn_reported"] is False


def test_truth_window_is_inclusive_and_duplicate_alert_is_not_an_extra_tp() -> None:
    config = load_alert_plus_config(ROOT / "config" / "alert_plus_2014.yaml")
    events = load_alert_plus_events(config.event_catalog)
    event = events["GLE77"]
    classified = classify_alert_times(
        [
            pd.Timestamp(event.evaluation_start_utc) - pd.Timedelta(minutes=1),
            pd.Timestamp(event.evaluation_start_utc),
            pd.Timestamp(event.official_onset_utc),
            pd.Timestamp(event.evaluation_end_utc),
            pd.Timestamp(event.evaluation_end_utc) + pd.Timedelta(minutes=1),
        ],
        {"GLE77": event},
    )
    assert classified["classification"].tolist() == [
        "false_alert",
        "true_positive",
        "gle_window_extra",
        "gle_window_extra",
        "false_alert",
    ]


def test_six_hour_false_alert_episode_boundary() -> None:
    events = pd.DataFrame(
        {
            "general_alert_time": pd.to_datetime(
                [
                    "2019-01-01T00:00:00Z",
                    "2019-01-01T06:00:00Z",
                    "2019-01-01T12:00:01Z",
                    "2019-01-02T00:00:00Z",
                ],
                utc=True,
            ),
            "classification": [
                "false_alert",
                "false_alert",
                "false_alert",
                "true_positive",
            ],
        }
    )
    assigned, count = assign_operational_fp_episodes(events, episode_gap_hours=6)
    assert count == 2
    assert assigned["operational_episode_id"].tolist() == [
        "FP-0001",
        "FP-0001",
        "FP-0002",
        "",
    ]


def test_raw_cleanup_requires_verified_hash_and_explicit_delete(tmp_path) -> None:
    raw = tmp_path / "raw.txt"
    raw.write_text("nmdb-response", encoding="utf-8")
    processed = tmp_path / "processed"
    processed.mkdir()
    pd.DataFrame({"x": [1]}).to_parquet(
        processed / "nm_counts_1min.parquet", index=False
    )
    manifest = processed / "retrieval_manifest.json"
    manifest.write_text(
        json.dumps(
            [
                {
                    "status": "ok",
                    "raw_file": str(raw),
                    "raw_sha256": hashlib.sha256(raw.read_bytes()).hexdigest(),
                }
            ]
        ),
        encoding="utf-8",
    )
    dry_run = clean_verified_raw_responses([manifest])
    assert dry_run["verified_files"] == 1
    assert raw.exists()
    deleted = clean_verified_raw_responses([manifest], delete=True)
    assert deleted["deleted"] is True
    assert not raw.exists()
