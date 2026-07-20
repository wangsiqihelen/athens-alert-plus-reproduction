from datetime import datetime, timezone
from urllib.parse import parse_qs, urlparse

import pytest

from glealert.nmdb_client import build_nmdb_url, fetch_ascii


ASCII = """# NMDB response
  start_date_time   RCORR_E
2025-11-11 06:00:00; 92.106
"""


class FakeResponse:
    text = ASCII

    def raise_for_status(self) -> None:
        return None


class FakeSession:
    def __init__(self) -> None:
        self.calls: list[tuple[str, tuple[float, float]]] = []

    def get(self, url: str, timeout: tuple[float, float]) -> FakeResponse:
        self.calls.append((url, timeout))
        return FakeResponse()


def test_build_url_uses_wget_mode_and_repeated_station_parameters() -> None:
    url = build_nmdb_url(
        "https://www.nmdb.eu/nest/draw_graph.php",
        ["OULU", "SOPO"],
        datetime(2025, 11, 11, 6, 0, tzinfo=timezone.utc),
        datetime(2025, 11, 11, 6, 5, tzinfo=timezone.utc),
    )

    query = parse_qs(urlparse(url).query)
    assert query["wget"] == ["1"]
    assert query["stations[]"] == ["OULU", "SOPO"]
    assert query["output"] == ["ascii"]
    assert query["tabchoice"] == ["revori"]
    assert query["start_hour"] == ["06"]
    assert query["end_min"] == ["05"]


def test_fetch_ascii_caches_exact_raw_response(tmp_path) -> None:
    session = FakeSession()

    first = fetch_ascii("https://example.test/query", tmp_path, session=session)
    second = fetch_ascii("https://example.test/query", tmp_path, session=session)

    assert first.text == ASCII
    assert first.raw_file.read_text(encoding="utf-8") == ASCII
    assert first.from_cache is False
    assert second.from_cache is True
    assert second.text == ASCII
    assert len(session.calls) == 1


def test_fetch_ascii_rejects_html_error_pages(tmp_path) -> None:
    class HtmlResponse(FakeResponse):
        text = "<!DOCTYPE html><html><body>NEST form</body></html>"

    class HtmlSession(FakeSession):
        def get(self, url: str, timeout: tuple[float, float]) -> HtmlResponse:
            return HtmlResponse()

    with pytest.raises(ValueError, match="HTML instead of ASCII"):
        fetch_ascii("https://example.test/query", tmp_path, session=HtmlSession())

    assert list(tmp_path.iterdir()) == []
