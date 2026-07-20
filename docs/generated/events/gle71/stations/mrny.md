# GLE71 · MRNY

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 13 | 13 |
| First Station Alert | 2012-05-17T01:51:00+00:00 | 2012-05-17T01:51:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 10.06 | 10.06 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 MRNY station evidence](../../../assets/gle71/stations/mrny.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T01:58:00+00:00 | 132.10 | 121.87 | 2.36 | 127.78 | 4.32 | 6 | No |
| 2012-05-17T01:59:00+00:00 | 132.80 | 122.00 | 2.43 | 128.07 | 4.73 | 7 | No |
| 2012-05-17T02:00:00+00:00 | 135.18 | 122.17 | 2.63 | 128.74 | 6.44 | 8 | No |
| 2012-05-17T02:01:00+00:00 | 134.20 | 122.39 | 2.94 | 129.73 | 4.47 | 9 | No |
| 2012-05-17T02:02:00+00:00 | 132.93 | 122.50 | 3.15 | 130.36 | 2.57 | 10 | No |
| 2012-05-17T02:03:00+00:00 | 135.30 | 122.64 | 3.30 | 130.90 | 4.40 | 11 | No |
| 2012-05-17T02:04:00+00:00 | 136.22 | 122.88 | 3.46 | 131.53 | 4.69 | 12 | No |
| 2012-05-17T02:05:00+00:00 | 137.58 | 123.09 | 3.68 | 132.27 | 5.31 | 13 | No |
| 2012-05-17T02:12:00+00:00 | 139.62 | 124.91 | 5.57 | 138.83 | 0.79 | 6 | No |
| 2012-05-17T02:13:00+00:00 | 142.52 | 125.21 | 5.86 | 139.86 | 2.66 | 7 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
