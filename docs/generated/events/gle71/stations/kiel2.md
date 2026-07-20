# GLE71 · KIEL2

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2012-05-17T02:13:00+00:00 | 2012-05-17T02:13:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6.10 | 6.10 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 KIEL2 station evidence](../../../assets/gle71/stations/kiel2.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:18:00+00:00 | 191.61 | 178.55 | 2.78 | 185.51 | 6.10 | 1 | No |
| 2012-05-16T23:21:00+00:00 | 186.27 | 178.56 | 2.80 | 185.57 | 0.70 | 1 | No |
| 2012-05-17T00:06:00+00:00 | 188.90 | 179.35 | 3.63 | 188.41 | 0.49 | 1 | No |
| 2012-05-17T02:06:00+00:00 | 186.74 | 179.75 | 2.57 | 186.17 | 0.57 | 1 | No |
| 2012-05-17T02:11:00+00:00 | 187.29 | 179.91 | 2.51 | 186.20 | 1.09 | 1 | No |
| 2012-05-17T02:12:00+00:00 | 189.65 | 180.05 | 2.66 | 186.69 | 2.96 | 2 | No |
| 2012-05-17T02:13:00+00:00 | 186.76 | 180.10 | 2.64 | 186.70 | 0.06 | 3 | Yes |
| 2012-05-17T03:49:00+00:00 | 187.41 | 180.03 | 2.94 | 187.37 | 0.04 | 1 | No |
| 2012-05-17T05:39:00+00:00 | 190.08 | 178.90 | 2.77 | 185.83 | 4.25 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
