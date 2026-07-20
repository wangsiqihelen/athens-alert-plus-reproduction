# GLE74 · CALM

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.70 | 3.70 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 CALM station evidence](../../../assets/gle74/stations/calm.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:56:00+00:00 | 75.40 | 66.67 | 2.51 | 71.70 | 3.70 | 1 | No |
| 2024-05-11T02:34:00+00:00 | 72.18 | 66.94 | 2.28 | 71.50 | 0.68 | 1 | No |
| 2024-05-11T02:36:00+00:00 | 75.15 | 66.93 | 2.28 | 71.50 | 3.65 | 1 | No |
| 2024-05-11T02:39:00+00:00 | 71.97 | 66.88 | 2.32 | 71.51 | 0.46 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
