# GLE61 · NEWK

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.06 | 3.06 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 NEWK station evidence](../../../assets/gle61/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T00:46:00+00:00 | 92.60 | 88.78 | 1.52 | 91.82 | 0.78 | 1 | No |
| 2001-04-18T00:49:00+00:00 | 92.59 | 88.78 | 1.50 | 91.78 | 0.81 | 1 | No |
| 2001-04-18T02:52:00+00:00 | 94.64 | 88.15 | 2.07 | 92.30 | 2.34 | 1 | No |
| 2001-04-18T02:55:00+00:00 | 95.03 | 88.17 | 1.99 | 92.14 | 2.89 | 1 | No |
| 2001-04-18T03:00:00+00:00 | 93.47 | 88.31 | 2.08 | 92.46 | 1.01 | 1 | No |
| 2001-04-18T03:06:00+00:00 | 95.41 | 88.72 | 2.41 | 93.53 | 1.88 | 1 | No |
| 2001-04-18T03:07:00+00:00 | 96.74 | 88.76 | 2.46 | 93.68 | 3.06 | 2 | No |
| 2001-04-18T03:11:00+00:00 | 96.52 | 89.14 | 2.51 | 94.15 | 2.37 | 2 | No |
| 2001-04-18T03:15:00+00:00 | 97.06 | 89.56 | 2.76 | 95.09 | 1.97 | 1 | No |
| 2001-04-18T04:50:00+00:00 | 96.96 | 91.39 | 1.92 | 95.22 | 1.74 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
