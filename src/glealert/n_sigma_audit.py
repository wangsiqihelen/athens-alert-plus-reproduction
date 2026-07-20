from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd

from .station_alerts import load_station_alert_config, resolve_station_set


KNOWN_TABLE_A2_N_SIGMA = {
    "OULU": 2.0,
    "NEWK": 2.0,
    "FSMT": 2.0,
    "INVK": 2.0,
    "THUL": 2.0,
    "AATB": 3.0,
    "NANM": 3.0,
    "TXBY": 3.0,
    "JUNG": 4.5,
    "SOPB": 2.5,
    "SOPO": 2.5,
    "YKTK": 2.5,
}

AUDIT_COLUMNS = [
    "station",
    "expected_n_sigma",
    "observed_unique_n_sigma",
    "observed_matches_expected",
    "row_count",
    "valid_threshold_rows",
    "threshold_arithmetic_mismatches",
]


@dataclass(frozen=True)
class NSigmaAuditResult:
    report_path: Path
    station_results: pd.DataFrame
    known_value_results: pd.DataFrame
    missing_selected_stations: tuple[str, ...]
    unexpected_feature_stations: tuple[str, ...]
    passed: bool


def _file_sha256(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _format_values(values: list[float]) -> str:
    return "[" + ", ".join(f"{value:g}" for value in values) + "]"


def audit_n_sigma(
    features_path: str | Path,
    station_config_path: str | Path,
    station_set: str,
    output_path: str | Path,
    *,
    relative_tolerance: float = 1e-9,
    absolute_tolerance: float = 1e-10,
) -> NSigmaAuditResult:
    if relative_tolerance < 0 or absolute_tolerance < 0:
        raise ValueError("Audit tolerances must not be negative")
    source_path = Path(features_path)
    config_path = Path(station_config_path)
    destination = Path(output_path)
    required = {
        "station",
        "baseline_mean",
        "baseline_std",
        "n_sigma",
        "threshold",
    }
    features = pd.read_parquet(source_path)
    missing_columns = sorted(required.difference(features.columns))
    if missing_columns:
        raise ValueError(
            "Feature table is missing required columns: " + ", ".join(missing_columns)
        )
    features = features.copy()
    features["station"] = features["station"].astype(str).str.upper()
    for column in ["baseline_mean", "baseline_std", "n_sigma", "threshold"]:
        features[column] = pd.to_numeric(features[column], errors="coerce")

    config = load_station_alert_config(config_path)
    selected = resolve_station_set(config, station_set)
    selected_stations = set(selected.stations)
    feature_stations = set(features["station"].unique())
    missing_selected = tuple(sorted(selected_stations.difference(feature_stations)))
    unexpected = tuple(sorted(feature_stations.difference(selected_stations)))

    records: list[dict[str, object]] = []
    for station, rows in features.groupby("station", sort=True, observed=True):
        expected = selected.station_n_sigma.get(station, config.default_n_sigma)
        observed = sorted(rows["n_sigma"].dropna().unique().astype(float).tolist())
        observed_array = rows["n_sigma"].to_numpy(dtype=float)
        assignment_matches = (
            station in selected_stations
            and not np.isnan(observed_array).any()
            and bool(
                np.isclose(
                    observed_array,
                    expected,
                    rtol=relative_tolerance,
                    atol=absolute_tolerance,
                ).all()
            )
        )
        valid_threshold = rows[
            ["baseline_mean", "baseline_std", "n_sigma", "threshold"]
        ].notna().all(axis=1)
        valid_rows = rows.loc[valid_threshold]
        calculated = (
            valid_rows["baseline_mean"]
            + valid_rows["n_sigma"] * valid_rows["baseline_std"]
        )
        arithmetic_matches = np.isclose(
            valid_rows["threshold"].to_numpy(dtype=float),
            calculated.to_numpy(dtype=float),
            rtol=relative_tolerance,
            atol=absolute_tolerance,
        )
        records.append(
            {
                "station": station,
                "expected_n_sigma": expected,
                "observed_unique_n_sigma": _format_values(observed),
                "observed_matches_expected": assignment_matches,
                "row_count": len(rows),
                "valid_threshold_rows": int(valid_threshold.sum()),
                "threshold_arithmetic_mismatches": int(
                    (~arithmetic_matches).sum()
                ),
            }
        )
    station_results = pd.DataFrame.from_records(records, columns=AUDIT_COLUMNS)

    known_records: list[dict[str, object]] = []
    if selected.name == "alert_plus_table_a2":
        by_station = station_results.set_index("station")
        for station, published_value in KNOWN_TABLE_A2_N_SIGMA.items():
            configured_value = selected.station_n_sigma.get(station)
            observed_matches = (
                station in by_station.index
                and bool(by_station.loc[station, "observed_matches_expected"])
            )
            known_records.append(
                {
                    "station": station,
                    "published_expected_n_sigma": published_value,
                    "configured_n_sigma": configured_value,
                    "config_matches_published": configured_value is not None
                    and bool(
                        np.isclose(
                            configured_value,
                            published_value,
                            rtol=relative_tolerance,
                            atol=absolute_tolerance,
                        )
                    ),
                    "features_match_config": observed_matches,
                }
            )
    known_results = pd.DataFrame.from_records(known_records)
    assignments_pass = bool(
        not station_results.empty
        and station_results["observed_matches_expected"].all()
    )
    arithmetic_pass = bool(
        station_results["threshold_arithmetic_mismatches"].sum() == 0
    )
    known_pass = bool(
        known_results.empty
        or (
            known_results["config_matches_published"].all()
            and known_results["features_match_config"].all()
        )
    )
    passed = bool(
        assignments_pass
        and arithmetic_pass
        and known_pass
        and not missing_selected
        and not unexpected
    )

    destination.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# n_sigma Audit Report",
        "",
        f"- Overall result: **{'PASS' if passed else 'FAIL'}**",
        f"- Feature table: `{source_path}`",
        f"- Feature SHA-256: `{_file_sha256(source_path)}`",
        f"- Station config: `{config_path}`",
        f"- Selected station set: `{selected.name}`",
        f"- Feature rows: {len(features)}",
        f"- Feature stations: {len(feature_stations)}",
        f"- Configured stations in selected set: {len(selected_stations)}",
        f"- Missing selected-set stations: {', '.join(missing_selected) or 'None'}",
        f"- Unexpected feature stations: {', '.join(unexpected) or 'None'}",
        "",
        "## Station Assignment Audit",
        "",
        "| Station | Expected n_sigma | Observed unique n_sigma | Match | Rows | Valid threshold rows | Arithmetic mismatches |",
        "|---|---:|---|---|---:|---:|---:|",
    ]
    for row in station_results.itertuples(index=False):
        lines.append(
            f"| {row.station} | {row.expected_n_sigma:g} | "
            f"{row.observed_unique_n_sigma} | "
            f"{'yes' if row.observed_matches_expected else 'NO'} | "
            f"{row.row_count} | {row.valid_threshold_rows} | "
            f"{row.threshold_arithmetic_mismatches} |"
        )
    lines.extend(["", "## Known Table A2 Values", ""])
    if known_results.empty:
        lines.append(
            "Not applicable: the selected station set is not `alert_plus_table_a2`."
        )
    else:
        lines.extend(
            [
                "| Station | Published expected | Configured | Config matches | Features match config |",
                "|---|---:|---:|---|---|",
            ]
        )
        for row in known_results.itertuples(index=False):
            configured = (
                "missing"
                if pd.isna(row.configured_n_sigma)
                else f"{row.configured_n_sigma:g}"
            )
            lines.append(
                f"| {row.station} | {row.published_expected_n_sigma:g} | "
                f"{configured} | {'yes' if row.config_matches_published else 'NO'} | "
                f"{'yes' if row.features_match_config else 'NO'} |"
            )
    mismatch_total = int(
        station_results["threshold_arithmetic_mismatches"].sum()
    )
    valid_total = int(station_results["valid_threshold_rows"].sum())
    lines.extend(
        [
            "",
            "## Threshold Arithmetic Audit",
            "",
            "All valid threshold rows were checked using "
            "`threshold = baseline_mean + n_sigma * baseline_std`.",
            f"- Relative tolerance: {relative_tolerance:g}",
            f"- Absolute tolerance: {absolute_tolerance:g}",
            f"- Valid threshold rows checked: {valid_total}",
            f"- Arithmetic mismatch rows: {mismatch_total}",
            "",
            "## Conclusion",
            "",
            (
                "The selected feature table passes the station-assignment and threshold-arithmetic audit."
                if passed
                else "The selected feature table failed one or more audit checks. No threshold-source conclusion should be drawn until every mismatch is resolved."
            ),
        ]
    )
    destination.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return NSigmaAuditResult(
        report_path=destination,
        station_results=station_results,
        known_value_results=known_results,
        missing_selected_stations=missing_selected,
        unexpected_feature_stations=unexpected,
        passed=passed,
    )
