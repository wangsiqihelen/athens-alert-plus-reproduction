# GLE66 · AATB

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 14.25 | 14.25 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 AATB station evidence](../../../assets/gle66/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:09:00+00:00 | 1070.90 | 1039.76 | 8.27 | 1064.56 | 6.34 | 1 | No |
| 2003-10-29T18:10:00+00:00 | 1071.60 | 1039.90 | 8.49 | 1065.38 | 6.22 | 2 | No |
| 2003-10-29T18:12:00+00:00 | 1080.50 | 1040.04 | 8.74 | 1066.25 | 14.25 | 1 | No |
| 2003-10-29T18:15:00+00:00 | 1073.20 | 1040.88 | 10.05 | 1071.03 | 2.17 | 1 | No |
| 2003-10-29T18:18:00+00:00 | 1081.90 | 1042.59 | 12.02 | 1078.64 | 3.26 | 1 | No |
| 2003-10-29T22:14:00+00:00 | 1103.30 | 1080.78 | 7.06 | 1101.97 | 1.33 | 1 | No |
| 2003-10-29T23:44:00+00:00 | 1130.70 | 1095.72 | 11.33 | 1129.69 | 1.01 | 1 | No |
| 2003-10-29T23:50:00+00:00 | 1141.90 | 1098.94 | 13.83 | 1140.41 | 1.49 | 1 | No |
| 2003-10-29T23:55:00+00:00 | 1149.70 | 1102.06 | 14.64 | 1145.99 | 3.71 | 1 | No |
| 2003-10-30T00:00:00+00:00 | 1160.40 | 1105.80 | 16.12 | 1154.17 | 6.23 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
