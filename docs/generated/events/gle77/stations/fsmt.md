# GLE77 · FSMT

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 15 | 15 |
| First Station Alert | 2025-11-11T10:45:00+00:00 | 2025-11-11T10:46:00+00:00 |
| Station Alert starts | 4 | 4 |
| Maximum excess above threshold | 6.71 | 6.69 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 FSMT station evidence](../../../assets/gle77/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:59:00+00:00 | 196.78 | 182.96 | 3.55 | 190.07 | 6.71 | 7 | No |
| 2025-11-11T11:07:00+00:00 | 198.72 | 184.67 | 4.69 | 194.06 | 4.66 | 7 | No |
| 2025-11-11T11:08:00+00:00 | 196.83 | 184.90 | 4.87 | 194.64 | 2.19 | 8 | No |
| 2025-11-11T11:09:00+00:00 | 195.07 | 185.14 | 4.91 | 194.96 | 0.11 | 9 | No |
| 2025-11-11T11:10:00+00:00 | 200.48 | 185.41 | 5.12 | 195.64 | 4.84 | 10 | No |
| 2025-11-11T11:11:00+00:00 | 198.12 | 185.69 | 5.20 | 196.08 | 2.04 | 11 | No |
| 2025-11-11T11:12:00+00:00 | 197.71 | 185.98 | 5.32 | 196.63 | 1.08 | 12 | No |
| 2025-11-11T11:13:00+00:00 | 200.43 | 186.25 | 5.56 | 197.36 | 3.07 | 13 | No |
| 2025-11-11T11:14:00+00:00 | 203.18 | 186.54 | 5.64 | 197.82 | 5.36 | 14 | No |
| 2025-11-11T11:15:00+00:00 | 200.32 | 186.80 | 5.68 | 198.15 | 2.17 | 15 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
