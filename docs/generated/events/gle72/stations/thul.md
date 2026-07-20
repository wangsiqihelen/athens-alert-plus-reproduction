# GLE72 · THUL

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 2 |
| First Station Alert | 2017-09-10T16:50:00+00:00 | None |
| Station Alert starts | 1 | 0 |
| Maximum excess above threshold | 3.26 | 2.41 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `2017-09-10T16:58:00+00:00`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 THUL station evidence](../../../assets/gle72/stations/thul.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:31:00+00:00 | 131.82 | 126.36 | 1.95 | 130.25 | 1.57 | 1 | No |
| 2017-09-10T16:41:00+00:00 | 131.76 | 126.61 | 2.02 | 130.66 | 1.10 | 1 | No |
| 2017-09-10T16:43:00+00:00 | 130.86 | 126.54 | 2.04 | 130.61 | 0.25 | 1 | No |
| 2017-09-10T16:44:00+00:00 | 130.66 | 126.56 | 2.05 | 130.65 | 0.01 | 2 | No |
| 2017-09-10T16:48:00+00:00 | 132.92 | 126.75 | 2.23 | 131.21 | 1.71 | 1 | No |
| 2017-09-10T16:49:00+00:00 | 132.77 | 126.79 | 2.28 | 131.36 | 1.41 | 2 | No |
| 2017-09-10T16:50:00+00:00 | 131.51 | 126.93 | 2.27 | 131.46 | 0.05 | 3 | Yes |
| 2017-09-10T16:56:00+00:00 | 132.77 | 127.39 | 2.57 | 132.52 | 0.25 | 1 | No |
| 2017-09-10T17:11:00+00:00 | 136.75 | 128.18 | 2.65 | 133.49 | 3.26 | 1 | No |
| 2017-09-10T17:14:00+00:00 | 136.53 | 128.45 | 2.80 | 134.06 | 2.47 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
