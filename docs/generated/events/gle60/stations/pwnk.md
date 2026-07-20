# GLE60 · PWNK

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T13:59:00+00:00 | 2001-04-15T13:59:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 177.92 | 177.92 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 PWNK station evidence](../../../assets/gle60/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:04:00+00:00 | 335.52 | 185.95 | 4.01 | 193.96 | 141.56 | 8 | No |
| 2001-04-15T14:05:00+00:00 | 358.69 | 186.36 | 5.13 | 196.62 | 162.07 | 9 | No |
| 2001-04-15T14:06:00+00:00 | 379.99 | 187.17 | 7.45 | 202.07 | 177.92 | 10 | No |
| 2001-04-15T14:07:00+00:00 | 388.41 | 188.51 | 12.05 | 212.61 | 175.80 | 11 | No |
| 2001-04-15T14:08:00+00:00 | 396.97 | 190.24 | 17.61 | 225.46 | 171.51 | 12 | No |
| 2001-04-15T14:09:00+00:00 | 401.53 | 192.24 | 23.46 | 239.15 | 162.38 | 13 | No |
| 2001-04-15T14:10:00+00:00 | 404.96 | 194.75 | 29.85 | 254.44 | 150.52 | 14 | No |
| 2001-04-15T14:11:00+00:00 | 400.74 | 197.53 | 36.59 | 270.70 | 130.04 | 15 | No |
| 2001-04-15T14:12:00+00:00 | 396.15 | 200.78 | 43.47 | 287.71 | 108.44 | 16 | No |
| 2001-04-15T14:13:00+00:00 | 394.02 | 204.10 | 49.73 | 303.55 | 90.47 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
