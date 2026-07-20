# GLE72 · CALM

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
| Maximum excess above threshold | 2.67 | 2.67 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 CALM station evidence](../../../assets/gle72/stations/calm.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T15:53:00+00:00 | 77.45 | 71.49 | 2.51 | 76.51 | 0.94 | 1 | No |
| 2017-09-10T15:54:00+00:00 | 76.65 | 71.52 | 2.50 | 76.52 | 0.13 | 2 | No |
| 2017-09-10T16:26:00+00:00 | 76.70 | 71.41 | 2.21 | 75.83 | 0.87 | 1 | No |
| 2017-09-10T16:32:00+00:00 | 78.72 | 71.50 | 2.27 | 76.05 | 2.67 | 1 | No |
| 2017-09-10T16:53:00+00:00 | 77.33 | 72.04 | 2.41 | 76.86 | 0.48 | 1 | No |
| 2017-09-10T17:05:00+00:00 | 77.40 | 72.05 | 2.23 | 76.51 | 0.89 | 1 | No |
| 2017-09-10T17:54:00+00:00 | 75.77 | 71.93 | 1.85 | 75.63 | 0.13 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
