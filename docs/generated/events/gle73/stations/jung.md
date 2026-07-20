# GLE73 · JUNG

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -4.05 | -3.96 |

## Athens comparison

- Station-specific `n_sigma`: `4.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 JUNG station evidence](../../../assets/gle73/stations/jung.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:39:00+00:00 | 169.60 | 165.12 | 2.07 | 174.46 | -4.86 | 0 | No |
| 2021-10-28T15:52:00+00:00 | 168.82 | 165.13 | 2.18 | 174.96 | -6.13 | 0 | No |
| 2021-10-28T15:57:00+00:00 | 169.24 | 165.20 | 2.15 | 174.88 | -5.64 | 0 | No |
| 2021-10-28T16:07:00+00:00 | 171.03 | 165.39 | 2.15 | 175.08 | -4.05 | 0 | No |
| 2021-10-28T16:44:00+00:00 | 168.97 | 165.45 | 2.19 | 175.31 | -6.33 | 0 | No |
| 2021-10-28T17:02:00+00:00 | 170.90 | 165.15 | 2.21 | 175.09 | -4.19 | 0 | No |
| 2021-10-28T17:15:00+00:00 | 168.29 | 164.98 | 2.15 | 174.67 | -6.38 | 0 | No |
| 2021-10-28T17:19:00+00:00 | 169.75 | 165.00 | 2.22 | 174.98 | -5.23 | 0 | No |
| 2021-10-28T17:22:00+00:00 | 170.97 | 165.18 | 2.28 | 175.43 | -4.46 | 0 | No |
| 2021-10-28T17:36:00+00:00 | 170.27 | 165.23 | 2.43 | 176.17 | -5.89 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
