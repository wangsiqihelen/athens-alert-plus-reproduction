# GLE77 · KIEL2

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 6 | 6 |
| First Station Alert | 2025-11-11T10:22:00+00:00 | 2025-11-11T10:22:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 9.45 | 9.45 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 KIEL2 station evidence](../../../assets/gle77/stations/kiel2.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:17:00+00:00 | 167.22 | 154.54 | 3.21 | 162.56 | 4.66 | 1 | No |
| 2025-11-11T10:18:00+00:00 | 168.85 | 154.49 | 3.22 | 162.53 | 6.32 | 2 | No |
| 2025-11-11T10:20:00+00:00 | 171.24 | 154.85 | 3.45 | 163.48 | 7.76 | 1 | No |
| 2025-11-11T10:21:00+00:00 | 173.53 | 155.05 | 3.61 | 164.08 | 9.45 | 2 | No |
| 2025-11-11T10:22:00+00:00 | 164.67 | 155.09 | 3.64 | 164.20 | 0.47 | 3 | Yes |
| 2025-11-11T10:23:00+00:00 | 172.32 | 155.35 | 3.94 | 165.20 | 7.12 | 4 | No |
| 2025-11-11T10:24:00+00:00 | 173.68 | 155.60 | 4.31 | 166.36 | 7.32 | 5 | No |
| 2025-11-11T10:25:00+00:00 | 169.49 | 155.75 | 4.37 | 166.68 | 2.81 | 6 | No |
| 2025-11-11T10:28:00+00:00 | 172.58 | 156.41 | 5.40 | 169.91 | 2.67 | 1 | No |
| 2025-11-11T11:13:00+00:00 | 186.42 | 169.04 | 6.17 | 184.46 | 1.96 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
