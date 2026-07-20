# GLE60 · KIEL

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T14:05:00+00:00 | 2001-04-15T14:05:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 15.40 | 15.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 KIEL station evidence](../../../assets/gle60/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:10:00+00:00 | 170.47 | 150.90 | 3.00 | 158.41 | 12.06 | 8 | No |
| 2001-04-15T14:11:00+00:00 | 171.27 | 151.09 | 3.28 | 159.30 | 11.97 | 9 | No |
| 2001-04-15T14:12:00+00:00 | 171.87 | 151.38 | 3.76 | 160.78 | 11.09 | 10 | No |
| 2001-04-15T14:13:00+00:00 | 175.63 | 151.68 | 4.20 | 162.17 | 13.46 | 11 | No |
| 2001-04-15T14:14:00+00:00 | 177.57 | 151.95 | 4.61 | 163.48 | 14.09 | 12 | No |
| 2001-04-15T14:15:00+00:00 | 178.40 | 152.31 | 5.27 | 165.48 | 12.92 | 13 | No |
| 2001-04-15T14:16:00+00:00 | 182.30 | 152.75 | 5.66 | 166.90 | 15.40 | 14 | No |
| 2001-04-15T14:17:00+00:00 | 173.63 | 153.11 | 6.13 | 168.43 | 5.20 | 15 | No |
| 2001-04-15T14:18:00+00:00 | 181.13 | 153.49 | 6.56 | 169.90 | 11.24 | 16 | No |
| 2001-04-15T14:19:00+00:00 | 180.80 | 153.85 | 7.16 | 171.74 | 9.06 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
