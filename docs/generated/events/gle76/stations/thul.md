# GLE76 · THUL

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.88 | 1.89 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 THUL station evidence](../../../assets/gle76/stations/thul.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T17:58:00+00:00 | 113.59 | 109.84 | 1.59 | 113.02 | 0.57 | 1 | No |
| 2024-11-21T18:18:00+00:00 | 114.69 | 109.76 | 1.53 | 112.81 | 1.88 | 1 | No |
| 2024-11-21T18:25:00+00:00 | 114.09 | 109.96 | 1.67 | 113.31 | 0.78 | 1 | No |
| 2024-11-21T18:26:00+00:00 | 114.00 | 109.95 | 1.66 | 113.28 | 0.72 | 2 | No |
| 2024-11-21T18:37:00+00:00 | 113.84 | 110.16 | 1.76 | 113.67 | 0.17 | 1 | No |
| 2024-11-21T19:05:00+00:00 | 114.34 | 110.63 | 1.80 | 114.24 | 0.10 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
