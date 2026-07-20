# GLE74 · SOPO

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2024-05-11T02:07:00+00:00 | 2024-05-11T02:08:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 4.47 | 4.47 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 SOPO station evidence](../../../assets/gle74/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:35:00+00:00 | 241.39 | 232.18 | 2.61 | 238.70 | 2.69 | 1 | No |
| 2024-05-11T01:53:00+00:00 | 240.80 | 232.92 | 2.82 | 239.98 | 0.82 | 1 | No |
| 2024-05-11T01:54:00+00:00 | 240.89 | 232.93 | 2.82 | 239.99 | 0.90 | 2 | No |
| 2024-05-11T02:01:00+00:00 | 241.19 | 233.41 | 2.94 | 240.76 | 0.43 | 1 | No |
| 2024-05-11T02:05:00+00:00 | 242.56 | 233.85 | 3.08 | 241.56 | 1.00 | 1 | No |
| 2024-05-11T02:06:00+00:00 | 246.32 | 233.94 | 3.17 | 241.85 | 4.47 | 2 | No |
| 2024-05-11T02:07:00+00:00 | 246.45 | 233.99 | 3.26 | 242.13 | 4.32 | 3 | Yes |
| 2024-05-11T02:10:00+00:00 | 244.32 | 234.42 | 3.39 | 242.89 | 1.43 | 1 | No |
| 2024-05-11T02:36:00+00:00 | 252.49 | 238.62 | 4.68 | 250.31 | 2.18 | 1 | No |
| 2024-05-11T02:38:00+00:00 | 251.62 | 239.04 | 4.62 | 250.60 | 1.02 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
