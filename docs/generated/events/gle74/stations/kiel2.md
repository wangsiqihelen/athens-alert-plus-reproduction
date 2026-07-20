# GLE74 · KIEL2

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
| Maximum excess above threshold | 1.97 | 1.97 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 KIEL2 station evidence](../../../assets/gle74/stations/kiel2.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T02:45:00+00:00 | 160.53 | 149.65 | 4.08 | 159.86 | 0.67 | 1 | No |
| 2024-05-11T02:49:00+00:00 | 161.11 | 150.13 | 4.28 | 160.82 | 0.29 | 1 | No |
| 2024-05-11T03:17:00+00:00 | 163.85 | 153.02 | 3.55 | 161.88 | 1.97 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
