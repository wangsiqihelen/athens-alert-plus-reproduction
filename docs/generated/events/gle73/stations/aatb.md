# GLE73 · AATB

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -9.79 | -9.79 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 AATB station evidence](../../../assets/gle73/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:39:00+00:00 | 1413.90 | 1389.05 | 13.16 | 1428.52 | -14.62 | 0 | No |
| 2021-10-28T15:44:00+00:00 | 1411.50 | 1389.06 | 13.07 | 1428.25 | -16.75 | 0 | No |
| 2021-10-28T15:50:00+00:00 | 1411.40 | 1390.64 | 12.69 | 1428.71 | -17.31 | 0 | No |
| 2021-10-28T15:51:00+00:00 | 1416.80 | 1390.89 | 12.81 | 1429.30 | -12.50 | 0 | No |
| 2021-10-28T15:55:00+00:00 | 1419.40 | 1390.62 | 12.85 | 1429.19 | -9.79 | 0 | No |
| 2021-10-28T16:26:00+00:00 | 1419.40 | 1391.31 | 14.13 | 1433.69 | -14.29 | 0 | No |
| 2021-10-28T17:13:00+00:00 | 1406.80 | 1389.07 | 12.72 | 1427.21 | -20.41 | 0 | No |
| 2021-10-28T17:21:00+00:00 | 1409.30 | 1389.28 | 13.54 | 1429.91 | -20.61 | 0 | No |
| 2021-10-28T17:33:00+00:00 | 1405.50 | 1387.12 | 12.85 | 1425.66 | -20.16 | 0 | No |
| 2021-10-28T17:50:00+00:00 | 1407.20 | 1386.94 | 12.22 | 1423.61 | -16.41 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
