# GLE72 · OULU

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 6.07 | 6.07 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 OULU station evidence](../../../assets/gle72/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:27:00+00:00 | 110.73 | 106.46 | 2.03 | 110.51 | 0.22 | 1 | No |
| 2017-09-10T16:31:00+00:00 | 111.45 | 106.29 | 2.01 | 110.31 | 1.14 | 1 | No |
| 2017-09-10T16:42:00+00:00 | 113.01 | 106.74 | 1.99 | 110.72 | 2.29 | 1 | No |
| 2017-09-10T16:46:00+00:00 | 111.76 | 106.81 | 1.99 | 110.79 | 0.96 | 1 | No |
| 2017-09-10T16:49:00+00:00 | 114.02 | 107.04 | 2.19 | 111.42 | 2.60 | 1 | No |
| 2017-09-10T16:50:00+00:00 | 117.55 | 107.09 | 2.20 | 111.48 | 6.07 | 2 | No |
| 2017-09-10T16:54:00+00:00 | 112.05 | 107.38 | 2.32 | 112.02 | 0.03 | 1 | No |
| 2017-09-10T16:56:00+00:00 | 114.97 | 107.72 | 2.77 | 113.26 | 1.72 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
