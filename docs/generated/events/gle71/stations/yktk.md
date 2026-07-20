# GLE71 · YKTK

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.46 | 1.46 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 YKTK station evidence](../../../assets/gle71/stations/yktk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T00:22:00+00:00 | 223.87 | 216.76 | 2.41 | 222.78 | 1.09 | 1 | No |
| 2012-05-17T01:29:00+00:00 | 223.47 | 217.90 | 2.07 | 223.06 | 0.41 | 1 | No |
| 2012-05-17T02:10:00+00:00 | 225.47 | 218.93 | 2.25 | 224.56 | 0.90 | 1 | No |
| 2012-05-17T02:15:00+00:00 | 226.53 | 219.13 | 2.38 | 225.07 | 1.46 | 1 | No |
| 2012-05-17T02:18:00+00:00 | 226.40 | 219.40 | 2.63 | 225.97 | 0.43 | 1 | No |
| 2012-05-17T02:19:00+00:00 | 226.93 | 219.45 | 2.70 | 226.21 | 0.72 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
