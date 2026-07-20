from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode

import requests


@dataclass(frozen=True)
class FetchResult:
    text: str
    url: str
    raw_file: Path
    retrieved_at_utc: datetime
    from_cache: bool
    sha256: str


def build_nmdb_url(
    base_url: str,
    stations: tuple[str, ...] | list[str],
    start_utc: datetime,
    end_utc: datetime,
    *,
    tabchoice: str = "revori",
    dtype: str = "corr_for_efficiency",
    tresolution: int = 0,
    yunits: int = 0,
    display_null: int = 1,
) -> str:
    """Build a command-line-safe NEST URL for an inclusive time interval."""
    if not stations:
        raise ValueError("At least one station is required")
    start = start_utc.astimezone(timezone.utc)
    end = end_utc.astimezone(timezone.utc)
    if start > end:
        raise ValueError("start_utc must not be later than end_utc")

    params: list[tuple[str, str | int]] = [("wget", 1)]
    params.extend(("stations[]", station.upper()) for station in stations)
    params.extend(
        [
            ("output", "ascii"),
            ("tabchoice", tabchoice),
            ("dtype", dtype),
            ("date_choice", "bydate"),
            ("start_year", start.year),
            ("start_month", start.month),
            ("start_day", start.day),
            ("start_hour", f"{start.hour:02d}"),
            ("start_min", f"{start.minute:02d}"),
            ("end_year", end.year),
            ("end_month", end.month),
            ("end_day", end.day),
            ("end_hour", f"{end.hour:02d}"),
            ("end_min", f"{end.minute:02d}"),
            ("tresolution", tresolution),
            ("yunits", yunits),
            ("display_null", display_null),
        ]
    )
    return f"{base_url}?{urlencode(params)}"


def _validate_ascii_response(text: str) -> None:
    lowered = text.lstrip().lower()
    if lowered.startswith("<!doctype html") or lowered.startswith("<html"):
        raise ValueError("NMDB returned HTML instead of ASCII data")
    if "start_date_time" not in text and not any(
        line[:4].isdigit() and ";" in line for line in text.splitlines()
    ):
        raise ValueError("NMDB response does not contain an ASCII data table")


def fetch_ascii(
    url: str,
    raw_dir: str | Path,
    *,
    session: requests.Session | None = None,
    force: bool = False,
    timeout: tuple[float, float] = (10.0, 120.0),
) -> FetchResult:
    raw_path = Path(raw_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    url_hash = sha256(url.encode("utf-8")).hexdigest()
    cache_file = raw_path / f"nmdb_{url_hash[:20]}.txt"

    if cache_file.exists() and not force:
        text = cache_file.read_text(encoding="utf-8")
        _validate_ascii_response(text)
        retrieved_at = datetime.fromtimestamp(cache_file.stat().st_mtime, tz=timezone.utc)
        return FetchResult(
            text=text,
            url=url,
            raw_file=cache_file,
            retrieved_at_utc=retrieved_at,
            from_cache=True,
            sha256=sha256(text.encode("utf-8")).hexdigest(),
        )

    client = session or requests.Session()
    response = client.get(url, timeout=timeout)
    response.raise_for_status()
    text = response.text
    _validate_ascii_response(text)
    cache_file.write_text(text, encoding="utf-8")
    retrieved_at = datetime.now(timezone.utc)
    return FetchResult(
        text=text,
        url=url,
        raw_file=cache_file,
        retrieved_at_utc=retrieved_at,
        from_cache=False,
        sha256=sha256(text.encode("utf-8")).hexdigest(),
    )
