# GLE71 · APTY

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2012-05-17T01:57:00+00:00 | 2012-05-17T01:57:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 17.05 | 17.05 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 APTY station evidence](../../../assets/gle71/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T02:02:00+00:00 | 197.86 | 174.19 | 3.19 | 182.16 | 15.70 | 8 | No |
| 2012-05-17T02:03:00+00:00 | 192.75 | 174.38 | 3.47 | 183.05 | 9.70 | 9 | No |
| 2012-05-17T02:04:00+00:00 | 196.88 | 174.63 | 3.80 | 184.14 | 12.74 | 10 | No |
| 2012-05-17T02:05:00+00:00 | 194.45 | 175.02 | 4.35 | 185.89 | 8.56 | 11 | No |
| 2012-05-17T02:06:00+00:00 | 202.45 | 175.37 | 4.91 | 187.66 | 14.79 | 12 | No |
| 2012-05-17T02:07:00+00:00 | 199.10 | 175.82 | 5.73 | 190.15 | 8.95 | 13 | No |
| 2012-05-17T02:08:00+00:00 | 200.20 | 176.20 | 6.40 | 192.20 | 8.00 | 14 | No |
| 2012-05-17T02:09:00+00:00 | 201.17 | 176.62 | 6.64 | 193.23 | 7.94 | 15 | No |
| 2012-05-17T02:10:00+00:00 | 197.54 | 177.04 | 7.11 | 194.81 | 2.73 | 16 | No |
| 2012-05-17T02:11:00+00:00 | 202.54 | 177.37 | 7.44 | 195.98 | 6.56 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
