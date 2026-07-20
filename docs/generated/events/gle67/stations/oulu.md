# GLE67 · OULU

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2003-11-02T17:45:00+00:00 | 2003-11-02T17:45:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 3.78 | 3.78 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 OULU station evidence](../../../assets/gle67/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T15:00:00+00:00 | 89.70 | 84.28 | 2.09 | 88.46 | 1.24 | 1 | No |
| 2003-11-02T16:19:00+00:00 | 90.67 | 84.25 | 2.23 | 88.72 | 1.95 | 1 | No |
| 2003-11-02T17:39:00+00:00 | 90.68 | 85.63 | 1.97 | 89.57 | 1.11 | 1 | No |
| 2003-11-02T17:43:00+00:00 | 91.34 | 85.58 | 1.88 | 89.34 | 2.00 | 1 | No |
| 2003-11-02T17:44:00+00:00 | 93.04 | 85.55 | 1.85 | 89.26 | 3.78 | 2 | No |
| 2003-11-02T17:45:00+00:00 | 89.90 | 85.71 | 1.88 | 89.47 | 0.44 | 3 | Yes |
| 2003-11-02T17:48:00+00:00 | 91.61 | 85.87 | 1.93 | 89.74 | 1.87 | 2 | No |
| 2003-11-02T17:49:00+00:00 | 91.69 | 85.95 | 2.06 | 90.06 | 1.62 | 3 | No |
| 2003-11-02T17:56:00+00:00 | 92.53 | 86.68 | 2.43 | 91.53 | 1.00 | 1 | No |
| 2003-11-02T21:36:00+00:00 | 93.79 | 87.59 | 2.00 | 91.60 | 2.20 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
