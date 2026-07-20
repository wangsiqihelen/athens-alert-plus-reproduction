# GLE71 · FSMT

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 98.1% | 100.0% |
| Complete-baseline coverage | 26.6% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2012-05-17T02:10:00+00:00 | 2012-05-17T02:06:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.08 | 6.64 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 FSMT station evidence](../../../assets/gle71/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T02:04:00+00:00 | 223.42 | 215.89 | 2.92 | 221.74 | 1.68 | 1 | No |
| 2012-05-17T02:06:00+00:00 | 224.62 | 215.83 | 2.91 | 221.65 | 2.97 | 1 | No |
| 2012-05-17T02:08:00+00:00 | 227.40 | 216.08 | 3.12 | 222.33 | 5.07 | 1 | No |
| 2012-05-17T02:09:00+00:00 | 227.49 | 216.17 | 3.12 | 222.41 | 5.08 | 2 | No |
| 2012-05-17T02:10:00+00:00 | 223.78 | 216.30 | 3.26 | 222.81 | 0.97 | 3 | Yes |
| 2012-05-17T02:11:00+00:00 | 223.71 | 216.48 | 3.16 | 222.81 | 0.90 | 4 | No |
| 2012-05-17T02:13:00+00:00 | 226.54 | 216.69 | 3.24 | 223.18 | 3.36 | 1 | No |
| 2012-05-17T02:14:00+00:00 | 225.66 | 216.86 | 3.52 | 223.91 | 1.75 | 2 | No |
| 2012-05-17T02:15:00+00:00 | 228.89 | 217.02 | 3.78 | 224.58 | 4.31 | 3 | No |
| 2012-05-17T05:46:00+00:00 | 226.72 | 217.60 | 2.46 | 222.52 | 4.20 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
