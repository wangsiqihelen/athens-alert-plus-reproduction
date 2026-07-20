# GLE77 · JUNG1

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2025-11-11T10:40:00+00:00 | 2025-11-11T10:40:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.70 | 7.70 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 JUNG1 station evidence](../../../assets/gle77/stations/jung1.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:19:00+00:00 | 339.37 | 328.77 | 4.10 | 339.03 | 0.34 | 1 | No |
| 2025-11-11T10:21:00+00:00 | 346.29 | 328.81 | 4.06 | 338.95 | 7.34 | 1 | No |
| 2025-11-11T10:23:00+00:00 | 346.90 | 329.08 | 4.05 | 339.20 | 7.70 | 1 | No |
| 2025-11-11T10:30:00+00:00 | 347.77 | 330.07 | 5.20 | 343.08 | 4.69 | 1 | No |
| 2025-11-11T10:32:00+00:00 | 347.36 | 330.41 | 5.21 | 343.42 | 3.93 | 1 | No |
| 2025-11-11T10:35:00+00:00 | 347.86 | 330.86 | 5.33 | 344.18 | 3.68 | 1 | No |
| 2025-11-11T10:36:00+00:00 | 348.74 | 331.20 | 5.74 | 345.55 | 3.20 | 2 | No |
| 2025-11-11T10:39:00+00:00 | 350.27 | 331.99 | 6.38 | 347.94 | 2.32 | 2 | No |
| 2025-11-11T10:40:00+00:00 | 350.91 | 332.04 | 6.44 | 348.13 | 2.78 | 3 | Yes |
| 2025-11-11T10:41:00+00:00 | 350.54 | 332.34 | 6.74 | 349.21 | 1.34 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
