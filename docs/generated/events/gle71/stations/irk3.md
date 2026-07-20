# GLE71 · IRK3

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
| Maximum excess above threshold | 3.27 | 3.27 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 IRK3 station evidence](../../../assets/gle71/stations/irk3.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T01:08:00+00:00 | 438.00 | 428.50 | 3.43 | 437.07 | 0.93 | 1 | No |
| 2012-05-17T01:13:00+00:00 | 440.00 | 428.23 | 3.40 | 436.73 | 3.27 | 1 | No |
| 2012-05-17T01:52:00+00:00 | 440.00 | 429.63 | 3.83 | 439.21 | 0.79 | 1 | No |
| 2012-05-17T02:23:00+00:00 | 441.00 | 430.65 | 3.64 | 439.74 | 1.26 | 1 | No |
| 2012-05-17T04:43:00+00:00 | 442.00 | 432.42 | 3.83 | 442.00 | 0.00 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
