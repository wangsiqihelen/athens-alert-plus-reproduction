# GLE74 · NEWK

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.41 | 2.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 NEWK station evidence](../../../assets/gle74/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T02:01:00+00:00 | 83.89 | 80.50 | 1.65 | 83.79 | 0.10 | 1 | No |
| 2024-05-11T02:12:00+00:00 | 84.20 | 80.66 | 1.62 | 83.89 | 0.31 | 1 | No |
| 2024-05-11T02:14:00+00:00 | 85.57 | 80.80 | 1.54 | 83.87 | 1.70 | 1 | No |
| 2024-05-11T02:21:00+00:00 | 84.58 | 81.09 | 1.69 | 84.47 | 0.11 | 1 | No |
| 2024-05-11T02:22:00+00:00 | 85.55 | 81.04 | 1.69 | 84.41 | 1.14 | 2 | No |
| 2024-05-11T02:31:00+00:00 | 87.24 | 81.46 | 1.68 | 84.83 | 2.41 | 1 | No |
| 2024-05-11T03:04:00+00:00 | 86.81 | 82.31 | 1.81 | 85.94 | 0.87 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
