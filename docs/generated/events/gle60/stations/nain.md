# GLE60 · NAIN

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T14:00:00+00:00 | 2001-04-15T14:00:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 150.37 | 150.37 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 NAIN station evidence](../../../assets/gle60/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:05:00+00:00 | 325.60 | 189.06 | 6.15 | 204.43 | 121.17 | 8 | No |
| 2001-04-15T14:06:00+00:00 | 339.94 | 189.70 | 8.24 | 210.29 | 129.65 | 9 | No |
| 2001-04-15T14:07:00+00:00 | 369.81 | 190.88 | 11.43 | 219.44 | 150.37 | 10 | No |
| 2001-04-15T14:08:00+00:00 | 359.88 | 192.29 | 16.14 | 232.64 | 127.24 | 11 | No |
| 2001-04-15T14:09:00+00:00 | 362.69 | 193.94 | 20.33 | 244.76 | 117.93 | 12 | No |
| 2001-04-15T14:10:00+00:00 | 380.84 | 195.82 | 24.88 | 258.02 | 122.82 | 13 | No |
| 2001-04-15T14:11:00+00:00 | 378.85 | 198.15 | 29.95 | 273.03 | 105.82 | 14 | No |
| 2001-04-15T14:12:00+00:00 | 384.10 | 200.62 | 35.09 | 288.34 | 95.76 | 15 | No |
| 2001-04-15T14:13:00+00:00 | 379.42 | 203.71 | 41.26 | 306.85 | 72.57 | 16 | No |
| 2001-04-15T14:14:00+00:00 | 403.65 | 206.50 | 45.89 | 321.21 | 82.44 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
