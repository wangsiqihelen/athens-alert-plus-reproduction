# GLE76 · JUNG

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
| Maximum excess above threshold | -1.90 | -1.90 |

## Athens comparison

- Station-specific `n_sigma`: `4.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 JUNG station evidence](../../../assets/gle76/stations/jung.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:13:00+00:00 | 146.81 | 143.15 | 1.94 | 151.89 | -5.07 | 0 | No |
| 2024-11-21T18:19:00+00:00 | 146.25 | 143.22 | 1.88 | 151.66 | -5.41 | 0 | No |
| 2024-11-21T18:30:00+00:00 | 148.31 | 143.35 | 1.93 | 152.01 | -3.70 | 0 | No |
| 2024-11-21T18:41:00+00:00 | 146.75 | 143.17 | 1.94 | 151.89 | -5.14 | 0 | No |
| 2024-11-21T19:02:00+00:00 | 146.26 | 143.17 | 1.93 | 151.87 | -5.61 | 0 | No |
| 2024-11-21T19:15:00+00:00 | 150.24 | 143.20 | 1.99 | 152.14 | -1.90 | 0 | No |
| 2024-11-21T19:16:00+00:00 | 146.59 | 143.17 | 2.00 | 152.18 | -5.59 | 0 | No |
| 2024-11-21T19:18:00+00:00 | 146.68 | 143.13 | 1.99 | 152.11 | -5.42 | 0 | No |
| 2024-11-21T20:04:00+00:00 | 147.43 | 143.10 | 2.00 | 152.12 | -4.69 | 0 | No |
| 2024-11-21T20:10:00+00:00 | 148.70 | 143.21 | 2.03 | 152.35 | -3.64 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
