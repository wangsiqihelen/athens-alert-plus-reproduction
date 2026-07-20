# GLE73 · SOPO

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2021-10-28T16:06:00+00:00 | 2021-10-28T16:07:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.98 | 3.12 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 SOPO station evidence](../../../assets/gle73/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:48:00+00:00 | 335.79 | 324.41 | 3.36 | 332.81 | 2.98 | 1 | No |
| 2021-10-28T15:50:00+00:00 | 333.57 | 324.38 | 3.34 | 332.72 | 0.85 | 1 | No |
| 2021-10-28T16:04:00+00:00 | 337.42 | 325.24 | 4.34 | 336.09 | 1.33 | 1 | No |
| 2021-10-28T16:05:00+00:00 | 336.99 | 325.22 | 4.31 | 335.99 | 1.00 | 2 | No |
| 2021-10-28T16:06:00+00:00 | 337.61 | 325.19 | 4.29 | 335.91 | 1.70 | 3 | Yes |
| 2021-10-28T16:07:00+00:00 | 337.49 | 325.40 | 4.24 | 336.00 | 1.49 | 4 | No |
| 2021-10-28T16:09:00+00:00 | 337.59 | 325.68 | 4.53 | 337.01 | 0.58 | 1 | No |
| 2021-10-28T16:13:00+00:00 | 342.01 | 326.62 | 5.29 | 339.85 | 2.16 | 1 | No |
| 2021-10-28T16:14:00+00:00 | 340.16 | 326.79 | 5.29 | 340.02 | 0.14 | 2 | No |
| 2021-10-28T17:00:00+00:00 | 349.07 | 337.63 | 3.72 | 346.94 | 2.13 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
