# GLE77 · OULU

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:16:00+00:00 | 2025-11-11T10:16:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 55.52 | 55.52 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 OULU station evidence](../../../assets/gle77/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:21:00+00:00 | 147.90 | 91.10 | 2.94 | 96.98 | 50.92 | 8 | No |
| 2025-11-11T10:22:00+00:00 | 150.88 | 91.59 | 4.58 | 100.74 | 50.14 | 9 | No |
| 2025-11-11T10:23:00+00:00 | 157.17 | 92.11 | 6.14 | 104.38 | 52.79 | 10 | No |
| 2025-11-11T10:24:00+00:00 | 156.56 | 92.92 | 8.72 | 110.36 | 46.21 | 11 | No |
| 2025-11-11T10:25:00+00:00 | 153.37 | 93.85 | 11.11 | 116.06 | 37.31 | 12 | No |
| 2025-11-11T10:26:00+00:00 | 152.63 | 94.88 | 13.32 | 121.51 | 31.12 | 13 | No |
| 2025-11-11T10:27:00+00:00 | 155.26 | 95.83 | 14.96 | 125.75 | 29.51 | 14 | No |
| 2025-11-11T10:28:00+00:00 | 147.24 | 96.87 | 16.53 | 129.92 | 17.31 | 15 | No |
| 2025-11-11T10:29:00+00:00 | 151.74 | 97.94 | 18.26 | 134.45 | 17.29 | 16 | No |
| 2025-11-11T10:30:00+00:00 | 147.77 | 99.01 | 19.75 | 138.50 | 9.27 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
