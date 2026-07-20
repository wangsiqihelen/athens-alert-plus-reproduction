# GLE60 · MCMU

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T13:58:00+00:00 | 2001-04-15T13:58:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 130.25 | 130.25 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 MCMU station evidence](../../../assets/gle60/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:05:00+00:00 | 329.85 | 229.04 | 4.21 | 237.46 | 92.39 | 10 | No |
| 2001-04-15T14:06:00+00:00 | 338.92 | 229.54 | 5.80 | 241.13 | 97.79 | 11 | No |
| 2001-04-15T14:07:00+00:00 | 350.38 | 230.25 | 8.15 | 246.54 | 103.84 | 12 | No |
| 2001-04-15T14:08:00+00:00 | 361.63 | 231.32 | 11.16 | 253.63 | 108.00 | 13 | No |
| 2001-04-15T14:09:00+00:00 | 384.08 | 232.51 | 14.33 | 261.18 | 122.90 | 14 | No |
| 2001-04-15T14:10:00+00:00 | 390.50 | 233.98 | 18.01 | 270.00 | 120.50 | 15 | No |
| 2001-04-15T14:11:00+00:00 | 402.04 | 235.69 | 21.83 | 279.34 | 122.70 | 16 | No |
| 2001-04-15T14:12:00+00:00 | 418.08 | 237.54 | 25.54 | 288.63 | 129.45 | 17 | No |
| 2001-04-15T14:23:00+00:00 | 423.07 | 269.56 | 69.48 | 408.52 | 14.55 | 10 | No |
| 2001-04-15T14:24:00+00:00 | 423.24 | 272.59 | 71.40 | 415.38 | 7.86 | 11 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
