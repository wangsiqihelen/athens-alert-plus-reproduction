# GLE74 · TXBY

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.81 | -0.81 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 TXBY station evidence](../../../assets/gle74/stations/txby.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:35:00+00:00 | 89.87 | 86.83 | 1.71 | 91.96 | -2.09 | 0 | No |
| 2024-05-11T01:37:00+00:00 | 90.93 | 86.79 | 1.68 | 91.83 | -0.90 | 0 | No |
| 2024-05-11T01:49:00+00:00 | 91.20 | 87.17 | 1.82 | 92.61 | -1.41 | 0 | No |
| 2024-05-11T02:05:00+00:00 | 91.20 | 87.71 | 1.68 | 92.76 | -1.56 | 0 | No |
| 2024-05-11T02:10:00+00:00 | 92.00 | 87.76 | 1.68 | 92.81 | -0.81 | 0 | No |
| 2024-05-11T02:12:00+00:00 | 91.60 | 87.88 | 1.76 | 93.16 | -1.56 | 0 | No |
| 2024-05-11T02:19:00+00:00 | 92.53 | 88.24 | 1.80 | 93.64 | -1.11 | 0 | No |
| 2024-05-11T02:37:00+00:00 | 92.13 | 88.67 | 1.83 | 94.15 | -2.01 | 0 | No |
| 2024-05-11T03:08:00+00:00 | 93.33 | 89.60 | 1.77 | 94.92 | -1.59 | 0 | No |
| 2024-05-11T03:21:00+00:00 | 93.73 | 89.70 | 1.91 | 95.42 | -1.69 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
