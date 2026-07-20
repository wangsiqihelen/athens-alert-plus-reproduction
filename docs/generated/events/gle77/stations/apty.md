# GLE77 · APTY

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 15 | 15 |
| First Station Alert | 2025-11-11T10:18:00+00:00 | 2025-11-11T10:18:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 43.40 | 43.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 APTY station evidence](../../../assets/gle77/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:21:00+00:00 | 195.19 | 148.65 | 2.69 | 155.37 | 39.82 | 6 | No |
| 2025-11-11T10:22:00+00:00 | 200.20 | 148.81 | 3.20 | 156.80 | 43.40 | 7 | No |
| 2025-11-11T10:23:00+00:00 | 198.07 | 149.22 | 4.24 | 159.82 | 38.26 | 8 | No |
| 2025-11-11T10:24:00+00:00 | 201.06 | 149.75 | 5.62 | 163.81 | 37.25 | 9 | No |
| 2025-11-11T10:25:00+00:00 | 201.42 | 150.36 | 7.50 | 169.11 | 32.31 | 10 | No |
| 2025-11-11T10:26:00+00:00 | 202.65 | 151.09 | 9.16 | 173.99 | 28.66 | 11 | No |
| 2025-11-11T10:27:00+00:00 | 194.74 | 151.85 | 10.78 | 178.80 | 15.93 | 12 | No |
| 2025-11-11T10:28:00+00:00 | 198.96 | 152.67 | 12.46 | 183.81 | 15.15 | 13 | No |
| 2025-11-11T10:29:00+00:00 | 196.02 | 153.46 | 13.76 | 187.86 | 8.15 | 14 | No |
| 2025-11-11T10:30:00+00:00 | 193.42 | 154.37 | 15.04 | 191.96 | 1.46 | 15 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
