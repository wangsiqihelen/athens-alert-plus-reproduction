# GLE60 · MOSC

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T14:07:00+00:00 | 2001-04-15T14:07:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 31.49 | 31.49 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 MOSC station evidence](../../../assets/gle60/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:12:00+00:00 | 232.37 | 200.85 | 3.46 | 209.50 | 22.87 | 8 | No |
| 2001-04-15T14:13:00+00:00 | 242.78 | 201.16 | 4.05 | 211.29 | 31.49 | 9 | No |
| 2001-04-15T14:14:00+00:00 | 240.82 | 201.56 | 5.06 | 214.21 | 26.61 | 10 | No |
| 2001-04-15T14:15:00+00:00 | 238.45 | 201.97 | 6.02 | 217.03 | 21.42 | 11 | No |
| 2001-04-15T14:16:00+00:00 | 233.10 | 202.34 | 6.80 | 219.35 | 13.75 | 12 | No |
| 2001-04-15T14:17:00+00:00 | 243.15 | 202.72 | 7.51 | 221.48 | 21.67 | 13 | No |
| 2001-04-15T14:18:00+00:00 | 244.17 | 203.22 | 8.42 | 224.28 | 19.89 | 14 | No |
| 2001-04-15T14:19:00+00:00 | 248.97 | 203.95 | 9.83 | 228.53 | 20.44 | 15 | No |
| 2001-04-15T14:20:00+00:00 | 247.48 | 204.62 | 10.91 | 231.90 | 15.58 | 16 | No |
| 2001-04-15T14:21:00+00:00 | 247.05 | 205.24 | 11.74 | 234.59 | 12.46 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
