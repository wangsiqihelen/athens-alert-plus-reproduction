# GLE72 · AATB

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -3.01 | -3.01 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 AATB station evidence](../../../assets/gle72/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T15:57:00+00:00 | 1430.70 | 1411.68 | 10.37 | 1442.78 | -12.08 | 0 | No |
| 2017-09-10T16:02:00+00:00 | 1433.80 | 1411.58 | 9.96 | 1441.45 | -7.65 | 0 | No |
| 2017-09-10T16:06:00+00:00 | 1438.00 | 1412.05 | 10.57 | 1443.76 | -5.76 | 0 | No |
| 2017-09-10T16:19:00+00:00 | 1434.50 | 1413.41 | 10.75 | 1445.65 | -11.15 | 0 | No |
| 2017-09-10T16:21:00+00:00 | 1442.60 | 1413.40 | 10.74 | 1445.61 | -3.01 | 0 | No |
| 2017-09-10T16:23:00+00:00 | 1433.40 | 1413.86 | 10.90 | 1446.58 | -13.18 | 0 | No |
| 2017-09-10T17:12:00+00:00 | 1440.30 | 1413.83 | 11.09 | 1447.11 | -6.81 | 0 | No |
| 2017-09-10T17:33:00+00:00 | 1432.90 | 1413.04 | 9.92 | 1442.80 | -9.90 | 0 | No |
| 2017-09-10T17:37:00+00:00 | 1436.10 | 1413.32 | 9.32 | 1441.27 | -5.17 | 0 | No |
| 2017-09-10T17:48:00+00:00 | 1436.90 | 1414.56 | 10.10 | 1444.86 | -7.96 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
