# GLE72 · NEU3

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
| Maximum excess above threshold | -0.01 | -0.01 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 NEU3 station evidence](../../../assets/gle72/stations/neu3.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:02:00+00:00 | 1.26 | 0.98 | 0.15 | 1.35 | -0.09 | 0 | No |
| 2017-09-10T16:47:00+00:00 | 1.21 | 0.99 | 0.12 | 1.28 | -0.07 | 0 | No |
| 2017-09-10T16:49:00+00:00 | 1.19 | 0.98 | 0.12 | 1.28 | -0.09 | 0 | No |
| 2017-09-10T16:50:00+00:00 | 1.19 | 0.98 | 0.11 | 1.27 | -0.08 | 0 | No |
| 2017-09-10T16:56:00+00:00 | 1.29 | 0.99 | 0.12 | 1.29 | -0.01 | 0 | No |
| 2017-09-10T17:05:00+00:00 | 1.27 | 0.99 | 0.13 | 1.31 | -0.04 | 0 | No |
| 2017-09-10T17:08:00+00:00 | 1.27 | 0.98 | 0.13 | 1.30 | -0.03 | 0 | No |
| 2017-09-10T17:09:00+00:00 | 1.27 | 0.98 | 0.13 | 1.30 | -0.03 | 0 | No |
| 2017-09-10T17:32:00+00:00 | 1.28 | 1.01 | 0.14 | 1.36 | -0.08 | 0 | No |
| 2017-09-10T17:41:00+00:00 | 1.35 | 1.00 | 0.16 | 1.39 | -0.04 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
