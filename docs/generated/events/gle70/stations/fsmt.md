# GLE70 · FSMT

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.5% | 99.5% |
| Complete-baseline coverage | 85.0% | 85.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T03:06:00+00:00 | 2006-12-13T03:06:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 22.47 | 22.47 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 FSMT station evidence](../../../assets/gle70/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T03:14:00+00:00 | 235.61 | 209.60 | 3.33 | 216.26 | 19.35 | 11 | No |
| 2006-12-13T03:15:00+00:00 | 235.65 | 209.81 | 3.81 | 217.42 | 18.23 | 12 | No |
| 2006-12-13T03:16:00+00:00 | 237.18 | 210.10 | 4.25 | 218.60 | 18.58 | 13 | No |
| 2006-12-13T03:17:00+00:00 | 240.24 | 210.42 | 4.82 | 220.06 | 20.18 | 14 | No |
| 2006-12-13T03:18:00+00:00 | 241.15 | 210.75 | 5.36 | 221.47 | 19.68 | 15 | No |
| 2006-12-13T03:19:00+00:00 | 245.73 | 211.12 | 6.07 | 223.26 | 22.47 | 16 | No |
| 2006-12-13T03:20:00+00:00 | 243.59 | 211.53 | 6.84 | 225.21 | 18.38 | 17 | No |
| 2006-12-13T03:33:00+00:00 | 257.28 | 219.38 | 15.88 | 251.14 | 6.14 | 12 | No |
| 2006-12-13T03:34:00+00:00 | 256.77 | 220.03 | 16.29 | 252.62 | 4.15 | 13 | No |
| 2006-12-13T03:35:00+00:00 | 255.26 | 220.83 | 16.76 | 254.34 | 0.92 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
