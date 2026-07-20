# GLE70 · PWNK

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.8% | 99.8% |
| Complete-baseline coverage | 85.5% | 85.5% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T03:06:00+00:00 | 2006-12-13T03:06:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 26.42 | 26.42 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 PWNK station evidence](../../../assets/gle70/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T03:12:00+00:00 | 235.44 | 208.68 | 3.52 | 215.72 | 19.72 | 9 | No |
| 2006-12-13T03:13:00+00:00 | 237.70 | 208.90 | 3.84 | 216.59 | 21.11 | 10 | No |
| 2006-12-13T03:14:00+00:00 | 235.50 | 209.27 | 4.37 | 218.00 | 17.50 | 11 | No |
| 2006-12-13T03:15:00+00:00 | 232.13 | 209.63 | 5.05 | 219.73 | 12.40 | 12 | No |
| 2006-12-13T03:16:00+00:00 | 237.96 | 210.01 | 5.54 | 221.09 | 16.87 | 13 | No |
| 2006-12-13T03:17:00+00:00 | 241.02 | 210.45 | 6.42 | 223.28 | 17.74 | 14 | No |
| 2006-12-13T03:18:00+00:00 | 245.76 | 210.89 | 7.18 | 225.25 | 20.51 | 15 | No |
| 2006-12-13T03:19:00+00:00 | 246.05 | 211.37 | 7.96 | 227.29 | 18.76 | 16 | No |
| 2006-12-13T03:20:00+00:00 | 255.31 | 211.80 | 8.55 | 228.89 | 26.42 | 17 | No |
| 2006-12-13T03:31:00+00:00 | 252.17 | 218.99 | 15.99 | 250.97 | 1.20 | 10 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
