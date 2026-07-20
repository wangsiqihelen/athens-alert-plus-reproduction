# GLE72 · JUNG1

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -1.05 | -1.05 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 JUNG1 station evidence](../../../assets/gle72/stations/jung1.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T15:53:00+00:00 | 383.85 | 375.56 | 3.83 | 385.13 | -1.28 | 0 | No |
| 2017-09-10T15:54:00+00:00 | 382.20 | 375.50 | 3.84 | 385.11 | -2.90 | 0 | No |
| 2017-09-10T16:19:00+00:00 | 383.27 | 375.81 | 3.59 | 384.79 | -1.52 | 0 | No |
| 2017-09-10T16:34:00+00:00 | 381.64 | 375.73 | 3.90 | 385.48 | -3.84 | 0 | No |
| 2017-09-10T16:38:00+00:00 | 384.03 | 376.06 | 3.85 | 385.69 | -1.65 | 0 | No |
| 2017-09-10T16:52:00+00:00 | 385.61 | 376.21 | 4.18 | 386.66 | -1.05 | 0 | No |
| 2017-09-10T17:10:00+00:00 | 383.31 | 376.41 | 4.19 | 386.88 | -3.58 | 0 | No |
| 2017-09-10T17:14:00+00:00 | 383.92 | 376.61 | 4.09 | 386.83 | -2.92 | 0 | No |
| 2017-09-10T17:20:00+00:00 | 384.42 | 377.19 | 4.17 | 387.61 | -3.19 | 0 | No |
| 2017-09-10T18:01:00+00:00 | 384.23 | 376.81 | 3.68 | 386.00 | -1.77 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
