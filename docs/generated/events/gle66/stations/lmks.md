# GLE66 · LMKS

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 11 | 11 |
| First Station Alert | 2003-10-29T18:07:00+00:00 | 2003-10-29T18:07:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.52 | 5.52 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 LMKS station evidence](../../../assets/gle66/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:06:00+00:00 | 314.58 | 302.65 | 3.61 | 311.68 | 2.90 | 2 | No |
| 2003-10-29T18:07:00+00:00 | 313.08 | 302.73 | 3.68 | 311.93 | 1.16 | 3 | Yes |
| 2003-10-29T18:08:00+00:00 | 315.97 | 302.86 | 3.92 | 312.66 | 3.31 | 4 | No |
| 2003-10-29T18:09:00+00:00 | 318.88 | 303.03 | 4.13 | 313.37 | 5.52 | 5 | No |
| 2003-10-29T18:10:00+00:00 | 318.53 | 303.06 | 4.13 | 313.38 | 5.15 | 6 | No |
| 2003-10-29T18:11:00+00:00 | 316.15 | 303.24 | 4.40 | 314.25 | 1.90 | 7 | No |
| 2003-10-29T18:12:00+00:00 | 317.53 | 303.36 | 4.62 | 314.90 | 2.63 | 8 | No |
| 2003-10-29T18:13:00+00:00 | 316.80 | 303.51 | 4.78 | 315.46 | 1.34 | 9 | No |
| 2003-10-29T18:14:00+00:00 | 320.53 | 303.76 | 5.03 | 316.34 | 4.20 | 10 | No |
| 2003-10-29T18:15:00+00:00 | 321.45 | 304.02 | 5.40 | 317.51 | 3.94 | 11 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
