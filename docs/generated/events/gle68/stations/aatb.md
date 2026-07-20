# GLE68 · AATB

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.31 | -0.31 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 AATB station evidence](../../../assets/gle68/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T07:23:00+00:00 | 1410.90 | 1389.34 | 8.48 | 1414.78 | -3.88 | 0 | No |
| 2005-01-17T07:59:00+00:00 | 1412.50 | 1388.86 | 8.75 | 1415.12 | -2.62 | 0 | No |
| 2005-01-17T10:45:00+00:00 | 1404.50 | 1383.45 | 7.12 | 1404.81 | -0.31 | 0 | No |
| 2005-01-17T10:56:00+00:00 | 1398.40 | 1383.86 | 7.98 | 1407.79 | -9.39 | 0 | No |
| 2005-01-17T10:58:00+00:00 | 1402.40 | 1383.66 | 8.01 | 1407.70 | -5.30 | 0 | No |
| 2005-01-17T11:10:00+00:00 | 1403.40 | 1384.98 | 8.38 | 1410.14 | -6.74 | 0 | No |
| 2005-01-17T11:13:00+00:00 | 1403.50 | 1384.82 | 8.42 | 1410.07 | -6.57 | 0 | No |
| 2005-01-17T13:46:00+00:00 | 1388.60 | 1365.92 | 10.51 | 1397.45 | -8.85 | 0 | No |
| 2005-01-17T13:56:00+00:00 | 1392.70 | 1367.36 | 10.81 | 1399.80 | -7.10 | 0 | No |
| 2005-01-17T13:58:00+00:00 | 1392.10 | 1368.12 | 10.95 | 1400.98 | -8.88 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
