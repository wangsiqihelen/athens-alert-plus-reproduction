# GLE76 · INVK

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
| Maximum excess above threshold | 3.73 | 3.75 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 INVK station evidence](../../../assets/gle76/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:05:00+00:00 | 178.95 | 169.56 | 2.83 | 175.22 | 3.73 | 1 | No |
| 2024-11-21T18:09:00+00:00 | 176.24 | 169.61 | 2.72 | 175.06 | 1.18 | 1 | No |
| 2024-11-21T18:24:00+00:00 | 175.90 | 169.86 | 2.87 | 175.60 | 0.30 | 1 | No |
| 2024-11-21T18:25:00+00:00 | 176.03 | 169.88 | 2.86 | 175.61 | 0.42 | 2 | No |
| 2024-11-21T18:56:00+00:00 | 176.34 | 170.69 | 2.83 | 176.34 | 0.00 | 1 | No |
| 2024-11-21T19:01:00+00:00 | 177.46 | 170.74 | 2.84 | 176.41 | 1.05 | 1 | No |
| 2024-11-21T19:09:00+00:00 | 178.69 | 171.05 | 3.02 | 177.09 | 1.60 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
