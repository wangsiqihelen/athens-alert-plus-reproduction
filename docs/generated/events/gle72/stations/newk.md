# GLE72 · NEWK

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.71 | 3.59 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 NEWK station evidence](../../../assets/gle72/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:28:00+00:00 | 102.79 | 97.70 | 2.33 | 102.35 | 0.44 | 1 | No |
| 2017-09-10T16:34:00+00:00 | 102.02 | 97.56 | 2.21 | 101.98 | 0.04 | 1 | No |
| 2017-09-10T16:40:00+00:00 | 103.29 | 97.56 | 2.28 | 102.11 | 1.18 | 1 | No |
| 2017-09-10T16:41:00+00:00 | 103.62 | 97.51 | 2.25 | 102.00 | 1.62 | 2 | No |
| 2017-09-10T16:48:00+00:00 | 104.96 | 97.72 | 2.43 | 102.58 | 2.38 | 1 | No |
| 2017-09-10T17:00:00+00:00 | 107.15 | 98.38 | 2.53 | 103.44 | 3.71 | 1 | No |
| 2017-09-10T17:12:00+00:00 | 105.46 | 98.92 | 2.68 | 104.29 | 1.17 | 1 | No |
| 2017-09-10T17:41:00+00:00 | 105.08 | 100.06 | 2.49 | 105.03 | 0.05 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
