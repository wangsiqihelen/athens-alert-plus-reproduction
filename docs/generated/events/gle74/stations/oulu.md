# GLE74 · OULU

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2024-05-11T02:01:00+00:00 | 2024-05-11T02:01:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.62 | 2.62 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 OULU station evidence](../../../assets/gle74/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:46:00+00:00 | 93.43 | 89.02 | 2.07 | 93.16 | 0.27 | 1 | No |
| 2024-05-11T01:59:00+00:00 | 93.35 | 88.87 | 2.11 | 93.10 | 0.25 | 1 | No |
| 2024-05-11T02:00:00+00:00 | 93.14 | 88.87 | 2.11 | 93.10 | 0.04 | 2 | No |
| 2024-05-11T02:01:00+00:00 | 93.27 | 88.90 | 2.12 | 93.15 | 0.12 | 3 | Yes |
| 2024-05-11T02:06:00+00:00 | 93.88 | 88.96 | 2.23 | 93.43 | 0.45 | 1 | No |
| 2024-05-11T02:47:00+00:00 | 95.50 | 90.28 | 2.11 | 94.51 | 0.99 | 1 | No |
| 2024-05-11T02:48:00+00:00 | 97.11 | 90.24 | 2.13 | 94.49 | 2.62 | 2 | No |
| 2024-05-11T02:51:00+00:00 | 96.19 | 90.41 | 2.01 | 94.43 | 1.76 | 1 | No |
| 2024-05-11T02:55:00+00:00 | 95.46 | 90.74 | 2.21 | 95.15 | 0.31 | 1 | No |
| 2024-05-11T03:28:00+00:00 | 96.41 | 91.85 | 2.23 | 96.32 | 0.10 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
