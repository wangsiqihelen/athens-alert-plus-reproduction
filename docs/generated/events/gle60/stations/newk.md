# GLE60 · NEWK

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T14:03:00+00:00 | 2001-04-15T14:03:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 16.43 | 16.43 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 NEWK station evidence](../../../assets/gle60/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:08:00+00:00 | 102.55 | 85.53 | 2.41 | 90.36 | 12.19 | 8 | No |
| 2001-04-15T14:09:00+00:00 | 101.94 | 85.72 | 2.74 | 91.20 | 10.74 | 9 | No |
| 2001-04-15T14:10:00+00:00 | 109.38 | 86.02 | 3.47 | 92.95 | 16.43 | 10 | No |
| 2001-04-15T14:11:00+00:00 | 106.61 | 86.24 | 3.84 | 93.92 | 12.69 | 11 | No |
| 2001-04-15T14:12:00+00:00 | 108.69 | 86.55 | 4.41 | 95.37 | 13.32 | 12 | No |
| 2001-04-15T14:13:00+00:00 | 109.89 | 86.94 | 5.01 | 96.96 | 12.93 | 13 | No |
| 2001-04-15T14:14:00+00:00 | 106.41 | 87.25 | 5.38 | 98.01 | 8.40 | 14 | No |
| 2001-04-15T14:15:00+00:00 | 107.16 | 87.53 | 5.70 | 98.93 | 8.23 | 15 | No |
| 2001-04-15T14:16:00+00:00 | 107.95 | 87.89 | 6.36 | 100.61 | 7.34 | 16 | No |
| 2001-04-15T14:17:00+00:00 | 107.68 | 88.25 | 6.79 | 101.83 | 5.85 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
