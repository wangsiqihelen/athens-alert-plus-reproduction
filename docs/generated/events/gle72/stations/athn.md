# GLE72 · ATHN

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
| Maximum excess above threshold | -0.18 | -0.18 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 ATHN station evidence](../../../assets/gle72/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T15:56:00+00:00 | 59.43 | 56.02 | 1.51 | 59.78 | -0.35 | 0 | No |
| 2017-09-10T15:57:00+00:00 | 58.62 | 55.98 | 1.53 | 59.82 | -1.20 | 0 | No |
| 2017-09-10T16:02:00+00:00 | 59.81 | 56.03 | 1.64 | 60.12 | -0.31 | 0 | No |
| 2017-09-10T17:05:00+00:00 | 57.97 | 55.41 | 1.51 | 59.18 | -1.21 | 0 | No |
| 2017-09-10T17:06:00+00:00 | 58.82 | 55.43 | 1.50 | 59.19 | -0.37 | 0 | No |
| 2017-09-10T17:10:00+00:00 | 57.68 | 55.32 | 1.42 | 58.87 | -1.19 | 0 | No |
| 2017-09-10T17:17:00+00:00 | 58.39 | 55.53 | 1.45 | 59.16 | -0.77 | 0 | No |
| 2017-09-10T17:29:00+00:00 | 58.96 | 55.59 | 1.45 | 59.21 | -0.25 | 0 | No |
| 2017-09-10T17:39:00+00:00 | 59.26 | 55.58 | 1.55 | 59.44 | -0.18 | 0 | No |
| 2017-09-10T17:41:00+00:00 | 58.17 | 55.60 | 1.56 | 59.49 | -1.32 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
