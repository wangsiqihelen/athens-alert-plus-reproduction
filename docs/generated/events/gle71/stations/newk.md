# GLE71 · NEWK

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.16 | 2.14 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 NEWK station evidence](../../../assets/gle71/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:05:00+00:00 | 100.37 | 95.96 | 1.62 | 99.21 | 1.16 | 1 | No |
| 2012-05-16T23:12:00+00:00 | 99.67 | 96.14 | 1.75 | 99.64 | 0.03 | 1 | No |
| 2012-05-16T23:17:00+00:00 | 100.13 | 96.12 | 1.67 | 99.47 | 0.66 | 1 | No |
| 2012-05-17T00:27:00+00:00 | 99.99 | 95.87 | 1.60 | 99.07 | 0.92 | 1 | No |
| 2012-05-17T00:51:00+00:00 | 99.19 | 95.83 | 1.65 | 99.13 | 0.06 | 1 | No |
| 2012-05-17T02:09:00+00:00 | 99.54 | 95.92 | 1.70 | 99.31 | 0.23 | 1 | No |
| 2012-05-17T02:37:00+00:00 | 100.56 | 96.40 | 2.03 | 100.46 | 0.10 | 1 | No |
| 2012-05-17T05:07:00+00:00 | 99.71 | 95.49 | 1.72 | 98.93 | 0.78 | 1 | No |
| 2012-05-17T05:28:00+00:00 | 99.58 | 95.75 | 1.78 | 99.32 | 0.26 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
