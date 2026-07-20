# GLE60 · OULU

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
| Maximum excess above threshold | 23.09 | 23.09 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 OULU station evidence](../../../assets/gle60/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:14:00+00:00 | 120.46 | 94.02 | 3.76 | 101.55 | 18.91 | 12 | No |
| 2001-04-15T14:15:00+00:00 | 123.66 | 94.27 | 4.35 | 102.98 | 20.68 | 13 | No |
| 2001-04-15T14:16:00+00:00 | 124.28 | 94.58 | 4.88 | 104.34 | 19.94 | 14 | No |
| 2001-04-15T14:17:00+00:00 | 126.99 | 94.93 | 5.47 | 105.87 | 21.12 | 15 | No |
| 2001-04-15T14:18:00+00:00 | 123.76 | 95.36 | 6.27 | 107.89 | 15.88 | 16 | No |
| 2001-04-15T14:19:00+00:00 | 130.14 | 95.75 | 6.94 | 109.63 | 20.51 | 17 | No |
| 2001-04-15T14:33:00+00:00 | 143.03 | 104.91 | 16.87 | 138.65 | 4.39 | 13 | No |
| 2001-04-15T14:34:00+00:00 | 144.80 | 105.79 | 17.58 | 140.96 | 3.84 | 14 | No |
| 2001-04-15T14:35:00+00:00 | 149.13 | 106.62 | 18.05 | 142.73 | 6.41 | 15 | No |
| 2001-04-15T14:36:00+00:00 | 146.70 | 107.52 | 18.62 | 144.75 | 1.95 | 16 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
