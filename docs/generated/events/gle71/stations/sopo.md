# GLE71 · SOPO

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 15 |
| First Station Alert | 2012-05-17T02:00:00+00:00 | 2012-05-17T02:03:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 41.87 | 37.26 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 SOPO station evidence](../../../assets/gle71/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T02:05:00+00:00 | 399.87 | 344.43 | 5.59 | 358.39 | 41.48 | 8 | No |
| 2012-05-17T02:06:00+00:00 | 400.32 | 344.67 | 6.13 | 359.98 | 40.34 | 9 | No |
| 2012-05-17T02:07:00+00:00 | 403.47 | 344.99 | 6.65 | 361.60 | 41.87 | 10 | No |
| 2012-05-17T02:08:00+00:00 | 404.43 | 345.50 | 7.95 | 365.38 | 39.05 | 11 | No |
| 2012-05-17T02:09:00+00:00 | 402.43 | 346.17 | 9.53 | 369.99 | 32.44 | 12 | No |
| 2012-05-17T02:10:00+00:00 | 405.42 | 347.02 | 11.47 | 375.68 | 29.74 | 13 | No |
| 2012-05-17T02:11:00+00:00 | 394.53 | 347.87 | 13.34 | 381.23 | 13.30 | 14 | No |
| 2012-05-17T02:12:00+00:00 | 416.24 | 348.74 | 14.96 | 386.15 | 30.09 | 15 | No |
| 2012-05-17T02:13:00+00:00 | 401.16 | 349.75 | 16.53 | 391.06 | 10.10 | 16 | No |
| 2012-05-17T02:14:00+00:00 | 395.82 | 350.78 | 17.94 | 395.63 | 0.19 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
