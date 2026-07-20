# GLE72 · JUNG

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
| Maximum excess above threshold | -4.64 | -4.67 |

## Athens comparison

- Station-specific `n_sigma`: `4.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 JUNG station evidence](../../../assets/gle72/stations/jung.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:02:00+00:00 | 165.91 | 161.17 | 2.42 | 172.04 | -6.13 | 0 | No |
| 2017-09-10T16:30:00+00:00 | 164.66 | 160.96 | 2.21 | 170.92 | -6.26 | 0 | No |
| 2017-09-10T16:34:00+00:00 | 165.15 | 161.01 | 2.23 | 171.06 | -5.91 | 0 | No |
| 2017-09-10T16:36:00+00:00 | 165.23 | 161.11 | 2.24 | 171.21 | -5.98 | 0 | No |
| 2017-09-10T16:37:00+00:00 | 165.68 | 161.11 | 2.24 | 171.21 | -5.53 | 0 | No |
| 2017-09-10T16:54:00+00:00 | 165.33 | 161.53 | 2.17 | 171.29 | -5.96 | 0 | No |
| 2017-09-10T16:57:00+00:00 | 165.47 | 161.49 | 2.16 | 171.22 | -5.75 | 0 | No |
| 2017-09-10T17:08:00+00:00 | 165.40 | 161.77 | 2.14 | 171.42 | -6.02 | 0 | No |
| 2017-09-10T17:34:00+00:00 | 165.69 | 162.14 | 2.11 | 171.64 | -5.95 | 0 | No |
| 2017-09-10T17:47:00+00:00 | 166.52 | 161.91 | 2.06 | 171.16 | -4.64 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
