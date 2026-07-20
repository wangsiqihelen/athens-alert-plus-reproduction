# GLE77 · INVK

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 12 | 12 |
| First Station Alert | 2025-11-11T10:45:00+00:00 | 2025-11-11T10:46:00+00:00 |
| Station Alert starts | 3 | 3 |
| Maximum excess above threshold | 8.33 | 8.31 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 INVK station evidence](../../../assets/gle77/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T11:06:00+00:00 | 178.37 | 165.56 | 5.80 | 177.17 | 1.20 | 6 | No |
| 2025-11-11T11:07:00+00:00 | 180.60 | 165.88 | 5.98 | 177.84 | 2.76 | 7 | No |
| 2025-11-11T11:08:00+00:00 | 182.56 | 166.17 | 6.00 | 178.18 | 4.38 | 8 | No |
| 2025-11-11T11:09:00+00:00 | 184.86 | 166.50 | 6.21 | 178.92 | 5.94 | 9 | No |
| 2025-11-11T11:10:00+00:00 | 181.22 | 166.80 | 6.49 | 179.78 | 1.44 | 10 | No |
| 2025-11-11T11:11:00+00:00 | 183.07 | 167.11 | 6.75 | 180.62 | 2.45 | 11 | No |
| 2025-11-11T11:12:00+00:00 | 189.00 | 167.38 | 6.87 | 181.13 | 7.87 | 12 | No |
| 2025-11-11T11:25:00+00:00 | 194.47 | 172.66 | 8.87 | 190.41 | 4.06 | 7 | No |
| 2025-11-11T11:26:00+00:00 | 195.62 | 173.19 | 9.02 | 191.24 | 4.38 | 8 | No |
| 2025-11-11T11:27:00+00:00 | 193.11 | 173.62 | 9.31 | 192.23 | 0.88 | 9 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
