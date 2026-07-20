# GLE76 · AATB

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -10.38 | -10.38 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 AATB station evidence](../../../assets/gle76/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T17:56:00+00:00 | 1236.00 | 1218.42 | 12.58 | 1256.16 | -20.16 | 0 | No |
| 2024-11-21T18:11:00+00:00 | 1236.00 | 1217.72 | 12.18 | 1254.27 | -18.27 | 0 | No |
| 2024-11-21T18:13:00+00:00 | 1234.10 | 1217.76 | 12.18 | 1254.30 | -20.20 | 0 | No |
| 2024-11-21T18:20:00+00:00 | 1244.30 | 1217.69 | 12.33 | 1254.68 | -10.38 | 0 | No |
| 2024-11-21T18:33:00+00:00 | 1236.20 | 1216.96 | 12.21 | 1253.61 | -17.41 | 0 | No |
| 2024-11-21T19:27:00+00:00 | 1232.20 | 1213.57 | 12.41 | 1250.80 | -18.60 | 0 | No |
| 2024-11-21T19:37:00+00:00 | 1232.70 | 1214.10 | 12.47 | 1251.52 | -18.82 | 0 | No |
| 2024-11-21T19:52:00+00:00 | 1231.80 | 1213.48 | 11.62 | 1248.34 | -16.54 | 0 | No |
| 2024-11-21T20:03:00+00:00 | 1237.50 | 1212.95 | 12.36 | 1250.03 | -12.53 | 0 | No |
| 2024-11-21T20:08:00+00:00 | 1235.60 | 1213.16 | 12.20 | 1249.75 | -14.15 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
