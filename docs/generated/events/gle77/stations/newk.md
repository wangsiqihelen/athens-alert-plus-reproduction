# GLE77 · NEWK

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:12:00+00:00 | 2025-11-11T10:13:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 34.24 | 38.04 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 NEWK station evidence](../../../assets/gle77/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:17:00+00:00 | 104.52 | 73.73 | 1.70 | 77.12 | 27.40 | 8 | No |
| 2025-11-11T10:18:00+00:00 | 110.75 | 73.84 | 1.98 | 77.80 | 32.95 | 9 | No |
| 2025-11-11T10:19:00+00:00 | 114.50 | 74.14 | 3.06 | 80.26 | 34.24 | 10 | No |
| 2025-11-11T10:20:00+00:00 | 113.25 | 74.43 | 3.75 | 81.94 | 31.31 | 11 | No |
| 2025-11-11T10:21:00+00:00 | 115.82 | 74.80 | 4.80 | 84.40 | 31.42 | 12 | No |
| 2025-11-11T10:22:00+00:00 | 113.75 | 75.28 | 6.06 | 87.41 | 26.34 | 13 | No |
| 2025-11-11T10:23:00+00:00 | 118.59 | 75.78 | 7.14 | 90.06 | 28.53 | 14 | No |
| 2025-11-11T10:24:00+00:00 | 116.06 | 76.39 | 8.45 | 93.28 | 22.78 | 15 | No |
| 2025-11-11T10:25:00+00:00 | 117.29 | 77.11 | 9.74 | 96.60 | 20.69 | 16 | No |
| 2025-11-11T10:26:00+00:00 | 118.96 | 77.75 | 10.79 | 99.34 | 19.62 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
