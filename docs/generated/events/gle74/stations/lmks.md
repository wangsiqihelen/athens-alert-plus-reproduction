# GLE74 · LMKS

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
| Maximum excess above threshold | 6.41 | 6.41 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 LMKS station evidence](../../../assets/gle74/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T02:04:00+00:00 | 401.07 | 389.26 | 4.15 | 399.64 | 1.44 | 1 | No |
| 2024-05-11T02:05:00+00:00 | 405.85 | 389.41 | 4.01 | 399.45 | 6.41 | 2 | No |
| 2024-05-11T02:08:00+00:00 | 399.74 | 389.75 | 3.86 | 399.39 | 0.35 | 1 | No |
| 2024-05-11T02:18:00+00:00 | 405.96 | 391.35 | 4.65 | 402.99 | 2.97 | 1 | No |
| 2024-05-11T02:50:00+00:00 | 406.94 | 394.76 | 4.82 | 406.80 | 0.14 | 1 | No |
| 2024-05-11T02:56:00+00:00 | 408.70 | 395.39 | 5.15 | 408.27 | 0.43 | 1 | No |
| 2024-05-11T02:58:00+00:00 | 408.82 | 395.76 | 4.92 | 408.07 | 0.75 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
