# GLE60 · APTY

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
| Maximum excess above threshold | 19.51 | 19.51 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 APTY station evidence](../../../assets/gle60/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:10:00+00:00 | 174.60 | 151.41 | 3.04 | 159.00 | 15.60 | 8 | No |
| 2001-04-15T14:11:00+00:00 | 180.10 | 151.71 | 3.55 | 160.59 | 19.51 | 9 | No |
| 2001-04-15T14:12:00+00:00 | 180.60 | 152.04 | 4.19 | 162.51 | 18.09 | 10 | No |
| 2001-04-15T14:13:00+00:00 | 178.60 | 152.40 | 4.76 | 164.32 | 14.28 | 11 | No |
| 2001-04-15T14:14:00+00:00 | 183.40 | 152.74 | 5.42 | 166.29 | 17.11 | 12 | No |
| 2001-04-15T14:15:00+00:00 | 179.70 | 153.07 | 5.90 | 167.83 | 11.87 | 13 | No |
| 2001-04-15T14:16:00+00:00 | 179.50 | 153.52 | 6.48 | 169.73 | 9.77 | 14 | No |
| 2001-04-15T14:17:00+00:00 | 181.80 | 153.97 | 7.34 | 172.31 | 9.49 | 15 | No |
| 2001-04-15T14:18:00+00:00 | 184.60 | 154.49 | 8.07 | 174.67 | 9.93 | 16 | No |
| 2001-04-15T14:19:00+00:00 | 188.80 | 154.99 | 8.61 | 176.52 | 12.28 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
