# GLE69 · AATB

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.92 | 3.92 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 AATB station evidence](../../../assets/gle69/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T05:16:00+00:00 | 1358.60 | 1333.87 | 7.71 | 1357.02 | 1.58 | 1 | No |
| 2005-01-20T06:17:00+00:00 | 1369.20 | 1336.45 | 10.32 | 1367.41 | 1.79 | 1 | No |
| 2005-01-20T07:07:00+00:00 | 1363.80 | 1337.31 | 8.21 | 1361.93 | 1.87 | 1 | No |
| 2005-01-20T07:15:00+00:00 | 1371.70 | 1339.56 | 9.41 | 1367.78 | 3.92 | 1 | No |
| 2005-01-20T07:16:00+00:00 | 1372.20 | 1339.93 | 9.92 | 1369.69 | 2.51 | 2 | No |
| 2005-01-20T10:42:00+00:00 | 1361.30 | 1334.84 | 8.03 | 1358.92 | 2.38 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
