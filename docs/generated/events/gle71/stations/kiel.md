# GLE71 · KIEL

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
| Maximum excess above threshold | 3.43 | 3.43 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 KIEL station evidence](../../../assets/gle71/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:18:00+00:00 | 179.58 | 170.16 | 2.58 | 176.61 | 2.98 | 1 | No |
| 2012-05-17T00:06:00+00:00 | 178.65 | 170.01 | 3.32 | 178.31 | 0.34 | 1 | No |
| 2012-05-17T02:11:00+00:00 | 176.48 | 170.34 | 2.44 | 176.44 | 0.04 | 1 | No |
| 2012-05-17T02:12:00+00:00 | 178.43 | 170.46 | 2.55 | 176.83 | 1.61 | 2 | No |
| 2012-05-17T02:13:00+00:00 | 176.87 | 170.50 | 2.53 | 176.84 | 0.03 | 3 | Yes |
| 2012-05-17T02:19:00+00:00 | 177.92 | 170.77 | 2.85 | 177.91 | 0.01 | 1 | No |
| 2012-05-17T05:31:00+00:00 | 177.03 | 169.58 | 2.49 | 175.81 | 1.22 | 1 | No |
| 2012-05-17T05:39:00+00:00 | 179.50 | 169.92 | 2.46 | 176.07 | 3.43 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
