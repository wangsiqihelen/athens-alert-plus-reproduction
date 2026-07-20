# GLE71 · MOSC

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
| Maximum excess above threshold | 2.39 | 2.39 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 MOSC station evidence](../../../assets/gle71/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T01:47:00+00:00 | 258.07 | 248.85 | 3.48 | 257.56 | 0.51 | 1 | No |
| 2012-05-17T03:09:00+00:00 | 258.37 | 250.72 | 2.93 | 258.04 | 0.33 | 1 | No |
| 2012-05-17T04:35:00+00:00 | 257.64 | 248.36 | 3.60 | 257.35 | 0.29 | 1 | No |
| 2012-05-17T04:53:00+00:00 | 259.94 | 247.93 | 3.85 | 257.55 | 2.39 | 1 | No |
| 2012-05-17T05:42:00+00:00 | 257.94 | 248.89 | 3.45 | 257.52 | 0.42 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
