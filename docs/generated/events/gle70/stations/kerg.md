# GLE70 · KERG

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 84.6% | 84.6% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T02:52:00+00:00 | 2006-12-13T02:52:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 75.76 | 75.76 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 KERG station evidence](../../../assets/gle70/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T02:57:00+00:00 | 285.06 | 217.87 | 2.89 | 225.09 | 59.97 | 8 | No |
| 2006-12-13T02:58:00+00:00 | 290.96 | 218.06 | 3.31 | 226.33 | 64.63 | 9 | No |
| 2006-12-13T02:59:00+00:00 | 304.72 | 218.48 | 4.63 | 230.05 | 74.68 | 10 | No |
| 2006-12-13T03:00:00+00:00 | 306.38 | 218.93 | 5.50 | 232.67 | 73.71 | 11 | No |
| 2006-12-13T03:01:00+00:00 | 313.58 | 219.55 | 7.31 | 237.82 | 75.76 | 12 | No |
| 2006-12-13T03:02:00+00:00 | 318.82 | 220.54 | 9.84 | 245.14 | 73.68 | 13 | No |
| 2006-12-13T03:03:00+00:00 | 316.20 | 221.69 | 12.87 | 253.87 | 62.33 | 14 | No |
| 2006-12-13T03:04:00+00:00 | 314.24 | 222.86 | 15.67 | 262.04 | 52.20 | 15 | No |
| 2006-12-13T03:05:00+00:00 | 309.00 | 224.27 | 18.90 | 271.51 | 37.49 | 16 | No |
| 2006-12-13T03:06:00+00:00 | 301.80 | 225.66 | 21.66 | 279.82 | 21.98 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
