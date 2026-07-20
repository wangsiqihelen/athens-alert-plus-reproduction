# GLE65 · NEWK

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.36 | 3.36 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 NEWK station evidence](../../../assets/gle65/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T08:26:00+00:00 | 86.25 | 81.58 | 1.64 | 84.86 | 1.39 | 1 | No |
| 2003-10-28T10:07:00+00:00 | 87.87 | 82.79 | 1.53 | 85.84 | 2.03 | 1 | No |
| 2003-10-28T11:22:00+00:00 | 87.64 | 82.81 | 1.68 | 86.16 | 1.48 | 1 | No |
| 2003-10-28T11:43:00+00:00 | 87.93 | 83.71 | 1.79 | 87.29 | 0.64 | 1 | No |
| 2003-10-28T11:48:00+00:00 | 88.76 | 83.94 | 1.84 | 87.62 | 1.14 | 1 | No |
| 2003-10-28T11:49:00+00:00 | 89.60 | 84.03 | 1.90 | 87.83 | 1.77 | 2 | No |
| 2003-10-28T11:53:00+00:00 | 88.70 | 84.12 | 1.87 | 87.87 | 0.83 | 1 | No |
| 2003-10-28T12:26:00+00:00 | 91.37 | 86.36 | 1.77 | 89.90 | 1.47 | 1 | No |
| 2003-10-28T12:29:00+00:00 | 91.05 | 86.39 | 1.74 | 89.88 | 1.17 | 1 | No |
| 2003-10-28T13:41:00+00:00 | 93.28 | 86.67 | 1.63 | 89.92 | 3.36 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
