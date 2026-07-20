# GLE70 · NEWK

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 14 | 14 |
| First Station Alert | 2006-12-13T02:59:00+00:00 | 2006-12-13T02:59:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 23.77 | 24.73 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 NEWK station evidence](../../../assets/gle70/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T03:01:00+00:00 | 106.15 | 91.36 | 1.96 | 95.27 | 10.88 | 5 | No |
| 2006-12-13T03:02:00+00:00 | 111.28 | 91.46 | 1.91 | 95.28 | 16.00 | 6 | No |
| 2006-12-13T03:03:00+00:00 | 115.01 | 91.64 | 2.29 | 96.22 | 18.79 | 7 | No |
| 2006-12-13T03:04:00+00:00 | 120.99 | 91.79 | 2.71 | 97.22 | 23.77 | 8 | No |
| 2006-12-13T03:05:00+00:00 | 118.11 | 92.01 | 3.23 | 98.47 | 19.64 | 9 | No |
| 2006-12-13T03:06:00+00:00 | 116.03 | 92.30 | 3.57 | 99.44 | 16.59 | 10 | No |
| 2006-12-13T03:07:00+00:00 | 115.32 | 92.51 | 3.99 | 100.50 | 14.82 | 11 | No |
| 2006-12-13T03:08:00+00:00 | 111.00 | 92.83 | 4.67 | 102.17 | 8.83 | 12 | No |
| 2006-12-13T03:09:00+00:00 | 107.42 | 93.19 | 5.48 | 104.15 | 3.27 | 13 | No |
| 2006-12-13T03:10:00+00:00 | 107.57 | 93.65 | 6.55 | 106.75 | 0.82 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
