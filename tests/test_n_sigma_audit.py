from __future__ import annotations

from pathlib import Path

import pandas as pd

from glealert.n_sigma_audit import audit_n_sigma


def _write_config(path: Path) -> Path:
    path.write_text(
        "default_n_sigma: 2.5\n"
        "default_station_set: test_set\n"
        "station_sets:\n"
        "  test_set:\n"
        "    stations: [TEST]\n"
        "    station_configs:\n"
        "      TEST: {n_sigma: 2.0}\n",
        encoding="utf-8",
    )
    return path


def _write_features(path: Path, *, n_sigma: float = 2.0, threshold: float = 104.0) -> Path:
    pd.DataFrame(
        {
            "station": ["TEST", "TEST"],
            "baseline_mean": [100.0, pd.NA],
            "baseline_std": [2.0, pd.NA],
            "n_sigma": [n_sigma, n_sigma],
            "threshold": [threshold, pd.NA],
        }
    ).to_parquet(path, index=False)
    return path


def test_n_sigma_audit_passes_for_correct_synthetic_features(tmp_path: Path) -> None:
    result = audit_n_sigma(
        _write_features(tmp_path / "features.parquet"),
        _write_config(tmp_path / "stations.yaml"),
        "test_set",
        tmp_path / "audit.md",
    )

    assert result.passed
    assert bool(result.station_results.iloc[0]["observed_matches_expected"])
    assert result.station_results.iloc[0]["valid_threshold_rows"] == 1
    assert "Overall result: **PASS**" in result.report_path.read_text(encoding="utf-8")


def test_n_sigma_audit_catches_wrong_station_assignment(tmp_path: Path) -> None:
    result = audit_n_sigma(
        _write_features(tmp_path / "features.parquet", n_sigma=2.5, threshold=105.0),
        _write_config(tmp_path / "stations.yaml"),
        "test_set",
        tmp_path / "audit.md",
    )

    assert not result.passed
    assert not bool(result.station_results.iloc[0]["observed_matches_expected"])


def test_n_sigma_audit_catches_threshold_arithmetic_mismatch(tmp_path: Path) -> None:
    result = audit_n_sigma(
        _write_features(tmp_path / "features.parquet", threshold=104.5),
        _write_config(tmp_path / "stations.yaml"),
        "test_set",
        tmp_path / "audit.md",
    )

    assert not result.passed
    assert result.station_results.iloc[0]["threshold_arithmetic_mismatches"] == 1
