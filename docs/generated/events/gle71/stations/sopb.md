# GLE71 · SOPB

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 99.5% |
| Complete-baseline coverage | 100.0% | 71.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2012-05-17T01:58:00+00:00 | 2012-05-17T01:59:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 28.95 | 25.37 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 SOPB station evidence](../../../assets/gle71/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T02:03:00+00:00 | 194.50 | 168.54 | 2.60 | 175.03 | 19.47 | 8 | No |
| 2012-05-17T02:04:00+00:00 | 198.59 | 168.69 | 2.85 | 175.82 | 22.77 | 9 | No |
| 2012-05-17T02:05:00+00:00 | 205.17 | 168.75 | 2.99 | 176.22 | 28.95 | 10 | No |
| 2012-05-17T02:06:00+00:00 | 205.60 | 169.00 | 3.36 | 177.40 | 28.20 | 11 | No |
| 2012-05-17T02:07:00+00:00 | 201.15 | 169.28 | 3.89 | 179.00 | 22.15 | 12 | No |
| 2012-05-17T02:08:00+00:00 | 209.41 | 169.62 | 4.65 | 181.23 | 28.18 | 13 | No |
| 2012-05-17T02:09:00+00:00 | 207.87 | 170.06 | 5.64 | 184.16 | 23.71 | 14 | No |
| 2012-05-17T02:10:00+00:00 | 211.79 | 170.59 | 6.72 | 187.39 | 24.40 | 15 | No |
| 2012-05-17T02:11:00+00:00 | 205.07 | 171.19 | 8.06 | 191.34 | 13.73 | 16 | No |
| 2012-05-17T02:12:00+00:00 | 210.60 | 171.84 | 9.18 | 194.79 | 15.81 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
