# GLE60 · AATB

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2001-04-15T13:59:00+00:00 | 2001-04-15T13:59:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 29.92 | 29.92 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 AATB station evidence](../../../assets/gle60/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T13:57:00+00:00 | 1324.80 | 1296.28 | 9.28 | 1324.12 | 0.68 | 1 | No |
| 2001-04-15T13:58:00+00:00 | 1354.80 | 1296.69 | 9.39 | 1324.88 | 29.92 | 2 | No |
| 2001-04-15T13:59:00+00:00 | 1325.50 | 1296.33 | 9.08 | 1323.58 | 1.92 | 3 | Yes |
| 2001-04-15T14:00:00+00:00 | 1333.50 | 1296.68 | 8.94 | 1323.51 | 9.99 | 4 | No |
| 2001-04-15T14:01:00+00:00 | 1326.30 | 1296.69 | 8.94 | 1323.51 | 2.79 | 5 | No |
| 2001-04-15T14:03:00+00:00 | 1335.70 | 1297.49 | 9.26 | 1325.27 | 10.43 | 1 | No |
| 2001-04-15T14:08:00+00:00 | 1340.70 | 1299.83 | 13.20 | 1339.42 | 1.28 | 1 | No |
| 2001-04-15T14:11:00+00:00 | 1344.90 | 1301.71 | 14.19 | 1344.29 | 0.61 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
