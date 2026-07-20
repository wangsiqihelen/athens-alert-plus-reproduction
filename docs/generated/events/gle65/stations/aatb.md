# GLE65 · AATB

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 10.64 | 10.64 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 AATB station evidence](../../../assets/gle65/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:27:00+00:00 | 1332.20 | 1296.52 | 8.73 | 1322.72 | 9.48 | 1 | No |
| 2003-10-28T11:28:00+00:00 | 1329.60 | 1296.29 | 8.65 | 1322.25 | 7.35 | 2 | No |
| 2003-10-28T11:30:00+00:00 | 1323.90 | 1296.36 | 8.74 | 1322.59 | 1.31 | 1 | No |
| 2003-10-28T11:33:00+00:00 | 1338.90 | 1297.42 | 10.28 | 1328.26 | 10.64 | 1 | No |
| 2003-10-28T11:34:00+00:00 | 1340.00 | 1297.90 | 11.08 | 1331.15 | 8.85 | 2 | No |
| 2003-10-28T11:44:00+00:00 | 1350.40 | 1301.81 | 15.66 | 1348.79 | 1.61 | 1 | No |
| 2003-10-28T14:25:00+00:00 | 1331.00 | 1303.28 | 8.55 | 1328.94 | 2.06 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
