# GLE68 · NEWK

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.00 | 2.00 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 NEWK station evidence](../../../assets/gle68/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T07:08:00+00:00 | 98.44 | 93.40 | 1.69 | 96.78 | 1.66 | 1 | No |
| 2005-01-17T07:09:00+00:00 | 97.25 | 93.40 | 1.69 | 96.78 | 0.47 | 2 | No |
| 2005-01-17T07:16:00+00:00 | 99.13 | 93.51 | 1.81 | 97.13 | 2.00 | 1 | No |
| 2005-01-17T07:22:00+00:00 | 98.96 | 93.62 | 1.99 | 97.60 | 1.36 | 1 | No |
| 2005-01-17T07:38:00+00:00 | 98.00 | 93.72 | 1.99 | 97.70 | 0.30 | 1 | No |
| 2005-01-17T08:48:00+00:00 | 98.73 | 94.36 | 1.83 | 98.02 | 0.71 | 1 | No |
| 2005-01-17T10:28:00+00:00 | 97.09 | 93.25 | 1.83 | 96.91 | 0.18 | 1 | No |
| 2005-01-17T11:08:00+00:00 | 96.91 | 93.25 | 1.66 | 96.57 | 0.34 | 1 | No |
| 2005-01-17T11:29:00+00:00 | 97.98 | 93.68 | 1.57 | 96.82 | 1.16 | 1 | No |
| 2005-01-17T13:05:00+00:00 | 97.01 | 93.14 | 1.76 | 96.67 | 0.34 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
