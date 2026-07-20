# GLE72 · SOPB

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 3 |
| First Station Alert | None | 2017-09-10T16:57:00+00:00 |
| Station Alert starts | 0 | 1 |
| Maximum excess above threshold | 1.42 | 1.39 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `2017-09-10T16:58:00+00:00`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 SOPB station evidence](../../../assets/gle72/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:30:00+00:00 | 155.07 | 150.50 | 1.62 | 154.54 | 0.53 | 1 | No |
| 2017-09-10T16:41:00+00:00 | 155.51 | 150.86 | 1.66 | 155.00 | 0.51 | 1 | No |
| 2017-09-10T16:45:00+00:00 | 155.81 | 150.97 | 1.70 | 155.22 | 0.59 | 1 | No |
| 2017-09-10T16:52:00+00:00 | 157.19 | 151.33 | 1.96 | 156.24 | 0.95 | 1 | No |
| 2017-09-10T16:55:00+00:00 | 157.77 | 151.63 | 1.89 | 156.35 | 1.42 | 1 | No |
| 2017-09-10T16:56:00+00:00 | 157.37 | 151.68 | 1.93 | 156.49 | 0.88 | 2 | No |
| 2017-09-10T17:00:00+00:00 | 157.68 | 152.03 | 2.21 | 157.56 | 0.12 | 1 | No |
| 2017-09-10T17:02:00+00:00 | 159.01 | 152.27 | 2.40 | 158.26 | 0.75 | 1 | No |
| 2017-09-10T17:04:00+00:00 | 159.07 | 152.46 | 2.51 | 158.73 | 0.34 | 1 | No |
| 2017-09-10T17:27:00+00:00 | 163.02 | 155.52 | 2.83 | 162.59 | 0.43 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
