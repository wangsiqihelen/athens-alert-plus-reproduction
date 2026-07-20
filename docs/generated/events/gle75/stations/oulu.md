# GLE75 · OULU

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.36 | 2.36 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 OULU station evidence](../../../assets/gle75/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:06:00+00:00 | 104.05 | 97.95 | 2.11 | 102.17 | 1.89 | 1 | No |
| 2024-06-08T02:08:00+00:00 | 103.08 | 97.99 | 2.14 | 102.27 | 0.82 | 1 | No |
| 2024-06-08T02:12:00+00:00 | 102.85 | 97.88 | 2.36 | 102.61 | 0.23 | 1 | No |
| 2024-06-08T02:42:00+00:00 | 102.92 | 98.00 | 2.37 | 102.74 | 0.18 | 1 | No |
| 2024-06-08T02:57:00+00:00 | 105.13 | 98.21 | 2.28 | 102.77 | 2.36 | 1 | No |
| 2024-06-08T03:58:00+00:00 | 102.69 | 98.42 | 1.93 | 102.28 | 0.41 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
