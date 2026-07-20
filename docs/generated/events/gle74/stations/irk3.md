# GLE74 · IRK3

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
| Maximum excess above threshold | 5.47 | 5.47 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 IRK3 station evidence](../../../assets/gle74/stations/irk3.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:35:00+00:00 | 384.00 | 367.85 | 5.12 | 380.64 | 3.36 | 1 | No |
| 2024-05-11T01:36:00+00:00 | 383.00 | 367.95 | 5.02 | 380.49 | 2.51 | 2 | No |
| 2024-05-11T01:40:00+00:00 | 387.00 | 368.97 | 5.14 | 381.82 | 5.18 | 1 | No |
| 2024-05-11T02:45:00+00:00 | 393.00 | 377.35 | 4.98 | 389.79 | 3.21 | 1 | No |
| 2024-05-11T02:47:00+00:00 | 395.00 | 377.38 | 4.86 | 389.53 | 5.47 | 1 | No |
| 2024-05-11T02:55:00+00:00 | 393.00 | 378.82 | 5.30 | 392.06 | 0.94 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
