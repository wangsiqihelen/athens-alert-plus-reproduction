# GLE70 · AATB

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 14.98 | 14.98 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 AATB station evidence](../../../assets/gle70/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T04:26:00+00:00 | 1429.90 | 1405.95 | 7.84 | 1429.47 | 0.43 | 1 | No |
| 2006-12-13T04:28:00+00:00 | 1443.90 | 1405.77 | 7.71 | 1428.92 | 14.98 | 1 | No |
| 2006-12-13T04:29:00+00:00 | 1436.00 | 1405.49 | 7.38 | 1427.63 | 8.37 | 2 | No |
| 2006-12-13T04:32:00+00:00 | 1438.00 | 1405.91 | 8.00 | 1429.91 | 8.09 | 1 | No |
| 2006-12-13T04:33:00+00:00 | 1438.70 | 1406.41 | 7.59 | 1429.17 | 9.53 | 2 | No |
| 2006-12-13T04:47:00+00:00 | 1446.80 | 1410.99 | 11.72 | 1446.15 | 0.65 | 1 | No |
| 2006-12-13T06:03:00+00:00 | 1454.30 | 1410.82 | 10.19 | 1441.38 | 12.92 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
