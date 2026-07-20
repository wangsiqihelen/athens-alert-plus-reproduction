# GLE76 · NEWK

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.01 | 0.92 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 NEWK station evidence](../../../assets/gle76/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:16:00+00:00 | 90.80 | 86.85 | 1.95 | 90.74 | 0.06 | 1 | No |
| 2024-11-21T18:39:00+00:00 | 91.19 | 87.16 | 1.81 | 90.79 | 0.40 | 1 | No |
| 2024-11-21T19:45:00+00:00 | 91.20 | 86.79 | 1.70 | 90.19 | 1.01 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
