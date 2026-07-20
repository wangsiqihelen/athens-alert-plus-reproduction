# GLE60 · KERG

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T14:10:00+00:00 | 2001-04-15T14:10:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 31.99 | 31.99 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 KERG station evidence](../../../assets/gle60/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:18:00+00:00 | 224.47 | 190.38 | 4.49 | 201.61 | 22.85 | 11 | No |
| 2001-04-15T14:19:00+00:00 | 230.21 | 190.74 | 5.10 | 203.50 | 26.71 | 12 | No |
| 2001-04-15T14:20:00+00:00 | 232.76 | 191.11 | 5.74 | 205.47 | 27.28 | 13 | No |
| 2001-04-15T14:21:00+00:00 | 233.39 | 191.65 | 6.67 | 208.33 | 25.06 | 14 | No |
| 2001-04-15T14:22:00+00:00 | 242.96 | 192.12 | 7.54 | 210.97 | 31.99 | 15 | No |
| 2001-04-15T14:23:00+00:00 | 239.38 | 192.75 | 8.66 | 214.41 | 24.97 | 16 | No |
| 2001-04-15T14:24:00+00:00 | 243.21 | 193.28 | 9.58 | 217.23 | 25.97 | 17 | No |
| 2001-04-15T14:36:00+00:00 | 264.43 | 204.22 | 21.92 | 259.01 | 5.42 | 11 | No |
| 2001-04-15T14:37:00+00:00 | 263.42 | 205.50 | 23.01 | 263.02 | 0.39 | 12 | No |
| 2001-04-15T14:38:00+00:00 | 269.46 | 206.71 | 24.02 | 266.75 | 2.70 | 13 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
