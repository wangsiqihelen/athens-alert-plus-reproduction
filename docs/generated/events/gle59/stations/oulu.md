# GLE59 · OULU

[← Back to the GLE59 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2000-07-14T10:34:00+00:00 | 2000-07-14T10:34:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 19.49 | 19.49 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2000-07-14T10:37:00+00:00`.

## Time-series evidence

![GLE59 OULU station evidence](../../../assets/gle59/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2000-07-14T10:39:00+00:00 | 112.73 | 89.64 | 1.80 | 93.24 | 19.49 | 8 | No |
| 2000-07-14T10:40:00+00:00 | 112.25 | 89.84 | 2.57 | 94.97 | 17.28 | 9 | No |
| 2000-07-14T10:41:00+00:00 | 113.86 | 90.05 | 2.93 | 95.90 | 17.96 | 10 | No |
| 2000-07-14T10:42:00+00:00 | 111.80 | 90.29 | 3.48 | 97.26 | 14.54 | 11 | No |
| 2000-07-14T10:43:00+00:00 | 109.99 | 90.58 | 4.13 | 98.84 | 11.15 | 12 | No |
| 2000-07-14T10:44:00+00:00 | 115.84 | 90.87 | 4.78 | 100.44 | 15.40 | 13 | No |
| 2000-07-14T10:45:00+00:00 | 111.86 | 91.28 | 5.54 | 102.36 | 9.50 | 14 | No |
| 2000-07-14T10:46:00+00:00 | 113.80 | 91.64 | 6.17 | 103.97 | 9.83 | 15 | No |
| 2000-07-14T10:47:00+00:00 | 108.62 | 92.05 | 6.79 | 105.63 | 2.99 | 16 | No |
| 2000-07-14T10:48:00+00:00 | 111.14 | 92.42 | 7.25 | 106.91 | 4.23 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
