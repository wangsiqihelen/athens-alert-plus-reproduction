# GLE71 · JUNG1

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
| Maximum excess above threshold | 4.53 | 4.53 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 JUNG1 station evidence](../../../assets/gle71/stations/jung1.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:10:00+00:00 | 360.39 | 350.95 | 3.67 | 360.13 | 0.27 | 1 | No |
| 2012-05-17T00:00:00+00:00 | 364.09 | 352.40 | 4.20 | 362.90 | 1.19 | 1 | No |
| 2012-05-17T00:02:00+00:00 | 364.69 | 352.55 | 4.11 | 362.83 | 1.87 | 1 | No |
| 2012-05-17T00:07:00+00:00 | 364.40 | 352.58 | 4.30 | 363.34 | 1.05 | 1 | No |
| 2012-05-17T01:07:00+00:00 | 366.92 | 353.09 | 4.79 | 365.06 | 1.86 | 1 | No |
| 2012-05-17T02:27:00+00:00 | 363.26 | 352.18 | 4.10 | 362.44 | 0.82 | 1 | No |
| 2012-05-17T03:57:00+00:00 | 364.33 | 352.07 | 4.65 | 363.70 | 0.62 | 1 | No |
| 2012-05-17T05:17:00+00:00 | 367.60 | 352.87 | 4.08 | 363.07 | 4.53 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
