# GLE66 · FSMT

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2003-10-29T19:33:00+00:00 | 2003-10-29T19:33:00+00:00 |
| Station Alert starts | 3 | 3 |
| Maximum excess above threshold | 5.53 | 5.53 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 FSMT station evidence](../../../assets/gle66/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T19:33:00+00:00 | 157.63 | 148.21 | 1.95 | 152.10 | 5.53 | 3 | Yes |
| 2003-10-29T21:16:00+00:00 | 162.33 | 151.96 | 2.48 | 156.92 | 5.41 | 2 | No |
| 2003-10-29T21:17:00+00:00 | 157.88 | 152.00 | 2.50 | 157.00 | 0.88 | 3 | Yes |
| 2003-10-29T21:18:00+00:00 | 158.47 | 152.09 | 2.43 | 156.95 | 1.52 | 4 | No |
| 2003-10-29T21:35:00+00:00 | 164.78 | 153.27 | 3.44 | 160.16 | 4.62 | 2 | No |
| 2003-10-29T21:36:00+00:00 | 162.34 | 153.51 | 3.58 | 160.67 | 1.67 | 3 | Yes |
| 2003-10-29T21:37:00+00:00 | 160.82 | 153.48 | 3.56 | 160.59 | 0.23 | 4 | No |
| 2003-10-29T21:38:00+00:00 | 163.56 | 153.61 | 3.66 | 160.94 | 2.62 | 5 | No |
| 2003-10-29T21:44:00+00:00 | 164.82 | 154.44 | 4.36 | 163.15 | 1.67 | 3 | No |
| 2003-10-29T21:53:00+00:00 | 168.00 | 156.26 | 4.93 | 166.13 | 1.87 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
