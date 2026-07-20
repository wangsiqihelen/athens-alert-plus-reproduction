from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

from .config import RunConfig
from .nmdb_client import build_nmdb_url, fetch_ascii
from .nmdb_parse import (
    normalize_station_time,
    parse_nmdb_ascii,
    parse_nmdb_response_metadata,
    write_station_time_table,
)


TOLERANT_STATION_BATCH_SIZE = 16


def _empty_parsed() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "station": pd.Series(dtype="string"),
            "timestamp_utc": pd.Series(dtype="datetime64[ns, UTC]"),
            "value": pd.Series(dtype="Float64"),
        }
    )


def _validate_raw_timestamps(
    parsed: pd.DataFrame, start_utc: datetime, end_utc_exclusive: datetime
) -> None:
    timestamps = pd.to_datetime(parsed["timestamp_utc"], utc=True)
    if timestamps.empty:
        return
    if not timestamps.dt.second.eq(0).all() or not timestamps.dt.microsecond.eq(0).all():
        raise ValueError("NMDB timestamps must identify UTC minute starts")
    if (timestamps < pd.Timestamp(start_utc)).any() or (
        timestamps >= pd.Timestamp(end_utc_exclusive)
    ).any():
        raise ValueError("NMDB response timestamps fall outside the requested interval")


def download_event(
    config: RunConfig,
    *,
    force: bool = False,
    tolerate_station_failures: bool = False,
) -> tuple[Path, Path, pd.DataFrame]:
    output_dir = config.data.processed_dir / config.run_id
    table_path = output_dir / "nm_counts_1min.parquet"
    manifest_path = output_dir / "retrieval_manifest.json"
    manifests: list[dict[str, object]] = []
    frames: list[pd.DataFrame] = []

    cursor = config.event.start_utc
    while cursor < config.event.end_utc:
        chunk_end_exclusive = min(
            cursor + timedelta(hours=config.data.chunk_hours),
            config.event.end_utc,
        )
        if tolerate_station_failures:
            station_batches = [
                config.stations[index : index + TOLERANT_STATION_BATCH_SIZE]
                for index in range(0, len(config.stations), TOLERANT_STATION_BATCH_SIZE)
            ]
        else:
            station_batches = [config.stations]
        for stations in station_batches:
            batch_frames, batch_manifests = _download_station_batch(
                config,
                stations,
                cursor,
                chunk_end_exclusive,
                force=force,
                tolerate_station_failures=tolerate_station_failures,
            )
            frames.extend(batch_frames)
            manifests.extend(batch_manifests)
        cursor = chunk_end_exclusive

    table = pd.concat(frames, ignore_index=True).sort_values(
        ["station", "timestamp_utc"], ignore_index=True
    )
    write_station_time_table(table, table_path)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifests, indent=2) + "\n", encoding="utf-8")
    return table_path, manifest_path, table


def _download_station_batch(
    config: RunConfig,
    stations: tuple[str, ...],
    start_utc: datetime,
    end_utc_exclusive: datetime,
    *,
    force: bool,
    tolerate_station_failures: bool,
) -> tuple[list[pd.DataFrame], list[dict[str, object]]]:
    query_end_inclusive = end_utc_exclusive - timedelta(minutes=1)
    url = build_nmdb_url(
        config.data.base_url,
        stations,
        start_utc,
        query_end_inclusive,
        tabchoice=config.data.tabchoice,
        dtype=config.data.dtype,
        tresolution=config.data.tresolution,
        yunits=config.data.yunits,
        display_null=config.data.display_null,
    )
    try:
        result = fetch_ascii(url, config.data.raw_dir, force=force)
        metadata = parse_nmdb_response_metadata(
            result.text,
            expected_table=config.data.tabchoice,
            expected_dtype=config.data.dtype,
        )
        parsed = parse_nmdb_ascii(result.text, stations)
        _validate_raw_timestamps(parsed, start_utc, end_utc_exclusive)
        normalized = normalize_station_time(
            parsed,
            stations,
            start_utc,
            end_utc_exclusive,
            source_table=config.data.tabchoice,
            source_dtype=config.data.dtype,
            retrieved_at_utc=result.retrieved_at_utc,
            raw_file=result.raw_file,
            raw_sha256=result.sha256,
            original_resolution=metadata.original_resolution,
        )
        manifest = _manifest_entry(
            config,
            list(stations),
            start_utc,
            end_utc_exclusive,
            url=result.url,
            retrieved_at_utc=result.retrieved_at_utc,
            raw_file=str(result.raw_file),
            raw_sha256=result.sha256,
            from_cache=result.from_cache,
            status="ok",
            error_message=None,
        )
        return [normalized], [manifest]
    except Exception as bulk_error:
        if not tolerate_station_failures:
            raise
        bulk_error_message = str(bulk_error)

    frames: list[pd.DataFrame] = []
    manifests: list[dict[str, object]] = []
    for station in stations:
        station_url = build_nmdb_url(
            config.data.base_url,
            [station],
            start_utc,
            query_end_inclusive,
            tabchoice=config.data.tabchoice,
            dtype=config.data.dtype,
            tresolution=config.data.tresolution,
            yunits=config.data.yunits,
            display_null=config.data.display_null,
        )
        try:
            result = fetch_ascii(station_url, config.data.raw_dir, force=force)
            metadata = parse_nmdb_response_metadata(
                result.text,
                expected_table=config.data.tabchoice,
                expected_dtype=config.data.dtype,
            )
            parsed = parse_nmdb_ascii(result.text, [station])
            _validate_raw_timestamps(parsed, start_utc, end_utc_exclusive)
            retrieved_at = result.retrieved_at_utc
            raw_file = str(result.raw_file)
            raw_sha256 = result.sha256
            original_resolution = metadata.original_resolution
            manifest = _manifest_entry(
                config,
                [station],
                start_utc,
                end_utc_exclusive,
                url=result.url,
                retrieved_at_utc=retrieved_at,
                raw_file=raw_file,
                raw_sha256=result.sha256,
                from_cache=result.from_cache,
                status="ok",
                error_message=None,
            )
        except Exception as station_error:
            parsed = _empty_parsed()
            retrieved_at = datetime.now(timezone.utc)
            raw_file = ""
            raw_sha256 = ""
            original_resolution = "unavailable"
            manifest = _manifest_entry(
                config,
                [station],
                start_utc,
                end_utc_exclusive,
                url=station_url,
                retrieved_at_utc=retrieved_at,
                raw_file=raw_file,
                raw_sha256=None,
                from_cache=False,
                status="unavailable",
                error_message=(
                    f"batch request failed: {bulk_error_message}; "
                    f"station request failed: {station_error}"
                ),
            )
        frames.append(
            normalize_station_time(
                parsed,
                [station],
                start_utc,
                end_utc_exclusive,
                source_table=config.data.tabchoice,
                source_dtype=config.data.dtype,
                retrieved_at_utc=retrieved_at,
                raw_file=raw_file,
                raw_sha256=raw_sha256,
                original_resolution=original_resolution,
            )
        )
        manifests.append(manifest)
    return frames, manifests


def _manifest_entry(
    config: RunConfig,
    stations: list[str],
    start_utc: datetime,
    end_utc_exclusive: datetime,
    *,
    url: str,
    retrieved_at_utc: datetime,
    raw_file: str,
    raw_sha256: str | None,
    from_cache: bool,
    status: str,
    error_message: str | None,
) -> dict[str, object]:
    return {
        "run_id": config.run_id,
        "event": config.event.name,
        "stations": stations,
        "start_utc": start_utc.isoformat(),
        "end_utc_exclusive": end_utc_exclusive.isoformat(),
        "tabchoice": config.data.tabchoice,
        "dtype": config.data.dtype,
        "tresolution": config.data.tresolution,
        "url": url,
        "retrieved_at_utc": retrieved_at_utc.isoformat(),
        "raw_file": raw_file,
        "raw_sha256": raw_sha256,
        "from_cache": from_cache,
        "status": status,
        "error_message": error_message,
    }


def download_gle77(config: RunConfig, *, force: bool = False) -> tuple[Path, Path, pd.DataFrame]:
    """Backward-compatible entry point for the original GLE77 CLI."""
    return download_event(config, force=force)
