# GLE66 · MOSC

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.19 | 4.19 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 MOSC station evidence](../../../assets/gle66/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:30:00+00:00 | 165.64 | 157.04 | 3.16 | 164.94 | 0.70 | 1 | No |
| 2003-10-29T18:31:00+00:00 | 167.02 | 157.08 | 3.17 | 165.00 | 2.02 | 2 | No |
| 2003-10-29T18:38:00+00:00 | 171.05 | 157.68 | 3.67 | 166.86 | 4.19 | 1 | No |
| 2003-10-29T21:32:00+00:00 | 171.96 | 165.01 | 2.78 | 171.95 | 0.01 | 1 | No |
| 2003-10-29T22:02:00+00:00 | 176.36 | 166.06 | 3.36 | 174.47 | 1.89 | 1 | No |
| 2003-10-29T22:51:00+00:00 | 177.95 | 169.05 | 2.87 | 176.22 | 1.73 | 1 | No |
| 2003-10-29T23:47:00+00:00 | 177.46 | 168.77 | 3.29 | 177.00 | 0.46 | 1 | No |
| 2003-10-29T23:53:00+00:00 | 178.31 | 169.10 | 3.36 | 177.51 | 0.80 | 1 | No |
| 2003-10-29T23:56:00+00:00 | 178.45 | 169.33 | 3.45 | 177.95 | 0.50 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
