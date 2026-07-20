# GLE70 · INVK

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 14 | 14 |
| First Station Alert | 2006-12-13T03:05:00+00:00 | 2006-12-13T03:05:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 20.48 | 20.48 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 INVK station evidence](../../../assets/gle70/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T03:16:00+00:00 | 214.63 | 190.19 | 3.60 | 197.40 | 17.23 | 9 | No |
| 2006-12-13T03:17:00+00:00 | 214.35 | 190.56 | 4.29 | 199.13 | 15.22 | 10 | No |
| 2006-12-13T03:18:00+00:00 | 214.44 | 190.83 | 4.81 | 200.45 | 13.99 | 11 | No |
| 2006-12-13T03:19:00+00:00 | 219.19 | 191.17 | 5.33 | 201.83 | 17.36 | 12 | No |
| 2006-12-13T03:29:00+00:00 | 229.60 | 196.05 | 11.19 | 218.43 | 11.17 | 9 | No |
| 2006-12-13T03:30:00+00:00 | 227.01 | 196.60 | 11.61 | 219.82 | 7.19 | 10 | No |
| 2006-12-13T03:31:00+00:00 | 221.64 | 197.19 | 12.08 | 221.34 | 0.30 | 11 | No |
| 2006-12-13T03:32:00+00:00 | 223.96 | 197.82 | 12.62 | 223.06 | 0.90 | 12 | No |
| 2006-12-13T03:33:00+00:00 | 227.17 | 198.51 | 13.14 | 224.80 | 2.37 | 13 | No |
| 2006-12-13T03:34:00+00:00 | 226.57 | 199.22 | 13.66 | 226.54 | 0.03 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
