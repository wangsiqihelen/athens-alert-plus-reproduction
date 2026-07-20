# GLE77 · YKTK

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 16 | 16 |
| First Station Alert | 2025-11-11T10:35:00+00:00 | 2025-11-11T10:35:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 7.66 | 7.66 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 YKTK station evidence](../../../assets/gle77/stations/yktk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:41:00+00:00 | 196.40 | 184.26 | 2.85 | 191.38 | 5.02 | 9 | No |
| 2025-11-11T10:42:00+00:00 | 197.07 | 184.36 | 3.01 | 191.89 | 5.18 | 10 | No |
| 2025-11-11T10:43:00+00:00 | 197.07 | 184.54 | 3.34 | 192.89 | 4.18 | 11 | No |
| 2025-11-11T10:44:00+00:00 | 198.40 | 184.74 | 3.41 | 193.26 | 5.14 | 12 | No |
| 2025-11-11T10:45:00+00:00 | 202.13 | 185.02 | 3.80 | 194.53 | 7.61 | 13 | No |
| 2025-11-11T10:46:00+00:00 | 199.87 | 185.28 | 4.02 | 195.32 | 4.54 | 14 | No |
| 2025-11-11T10:47:00+00:00 | 200.00 | 185.47 | 4.27 | 196.14 | 3.86 | 15 | No |
| 2025-11-11T10:48:00+00:00 | 198.93 | 185.71 | 4.50 | 196.97 | 1.96 | 16 | No |
| 2025-11-11T10:59:00+00:00 | 209.47 | 188.95 | 7.55 | 207.83 | 1.64 | 9 | No |
| 2025-11-11T11:00:00+00:00 | 212.00 | 189.36 | 7.94 | 209.21 | 2.79 | 10 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
