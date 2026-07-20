# GLE76 · ROME

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.84 | -0.84 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 ROME station evidence](../../../assets/gle76/stations/rome.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T17:57:00+00:00 | 120.65 | 117.49 | 2.02 | 122.55 | -1.90 | 0 | No |
| 2024-11-21T18:11:00+00:00 | 121.05 | 117.46 | 2.00 | 122.46 | -1.41 | 0 | No |
| 2024-11-21T18:21:00+00:00 | 121.28 | 117.33 | 2.05 | 122.47 | -1.18 | 0 | No |
| 2024-11-21T18:30:00+00:00 | 120.92 | 117.49 | 2.04 | 122.59 | -1.67 | 0 | No |
| 2024-11-21T18:43:00+00:00 | 121.65 | 117.24 | 2.18 | 122.68 | -1.03 | 0 | No |
| 2024-11-21T18:48:00+00:00 | 120.55 | 117.27 | 2.13 | 122.59 | -2.04 | 0 | No |
| 2024-11-21T18:56:00+00:00 | 121.50 | 117.48 | 2.23 | 123.05 | -1.55 | 0 | No |
| 2024-11-21T19:15:00+00:00 | 122.60 | 117.62 | 2.33 | 123.44 | -0.84 | 0 | No |
| 2024-11-21T19:30:00+00:00 | 121.87 | 117.40 | 2.34 | 123.26 | -1.39 | 0 | No |
| 2024-11-21T19:42:00+00:00 | 121.95 | 117.50 | 2.27 | 123.18 | -1.23 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
