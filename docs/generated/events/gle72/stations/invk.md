# GLE72 · INVK

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.3% | 100.0% |
| Complete-baseline coverage | 98.5% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2017-09-10T16:52:00+00:00 | 2017-09-10T16:53:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 4.33 | 4.36 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `2017-09-10T16:58:00+00:00`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 INVK station evidence](../../../assets/gle72/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:41:00+00:00 | 200.37 | 194.33 | 2.43 | 199.20 | 1.17 | 1 | No |
| 2017-09-10T16:43:00+00:00 | 201.87 | 194.47 | 2.41 | 199.29 | 2.58 | 1 | No |
| 2017-09-10T16:50:00+00:00 | 202.56 | 194.77 | 2.72 | 200.20 | 2.36 | 1 | No |
| 2017-09-10T16:51:00+00:00 | 201.08 | 194.82 | 2.73 | 200.28 | 0.80 | 2 | No |
| 2017-09-10T16:52:00+00:00 | 200.82 | 194.84 | 2.72 | 200.29 | 0.53 | 3 | Yes |
| 2017-09-10T17:01:00+00:00 | 205.61 | 195.60 | 2.84 | 201.28 | 4.33 | 1 | No |
| 2017-09-10T17:02:00+00:00 | 201.76 | 195.71 | 2.78 | 201.27 | 0.49 | 2 | No |
| 2017-09-10T17:13:00+00:00 | 205.74 | 196.58 | 2.86 | 202.31 | 3.43 | 1 | No |
| 2017-09-10T18:03:00+00:00 | 207.55 | 200.65 | 2.82 | 206.29 | 1.26 | 1 | No |
| 2017-09-10T18:06:00+00:00 | 208.01 | 200.87 | 2.69 | 206.24 | 1.77 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
