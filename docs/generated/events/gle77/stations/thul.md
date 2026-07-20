# GLE77 · THUL

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 7 | 3 |
| First Station Alert | 2025-11-11T11:16:00+00:00 | 2025-11-11T11:51:00+00:00 |
| Station Alert starts | 2 | 1 |
| Maximum excess above threshold | 4.33 | 7.42 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 THUL station evidence](../../../assets/gle77/stations/thul.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T11:15:00+00:00 | 122.03 | 112.44 | 3.20 | 118.84 | 3.19 | 2 | No |
| 2025-11-11T11:16:00+00:00 | 119.66 | 112.61 | 3.19 | 119.00 | 0.66 | 3 | Yes |
| 2025-11-11T11:17:00+00:00 | 123.13 | 112.74 | 3.23 | 119.21 | 3.92 | 4 | No |
| 2025-11-11T11:18:00+00:00 | 119.93 | 112.91 | 3.37 | 119.64 | 0.29 | 5 | No |
| 2025-11-11T11:19:00+00:00 | 120.67 | 113.03 | 3.37 | 119.78 | 0.89 | 6 | No |
| 2025-11-11T11:20:00+00:00 | 121.70 | 113.23 | 3.38 | 119.99 | 1.71 | 7 | No |
| 2025-11-11T11:55:00+00:00 | 127.15 | 118.38 | 3.06 | 124.50 | 2.65 | 2 | No |
| 2025-11-11T11:56:00+00:00 | 126.66 | 118.58 | 3.06 | 124.70 | 1.96 | 3 | Yes |
| 2025-11-11T11:57:00+00:00 | 129.06 | 118.72 | 3.07 | 124.86 | 4.20 | 4 | No |
| 2025-11-11T11:58:00+00:00 | 125.76 | 118.87 | 3.13 | 125.13 | 0.63 | 5 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
