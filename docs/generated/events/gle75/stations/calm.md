# GLE75 · CALM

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
| Maximum excess above threshold | 4.05 | 4.05 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 CALM station evidence](../../../assets/gle75/stations/calm.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:19:00+00:00 | 74.85 | 70.05 | 2.21 | 74.47 | 0.38 | 1 | No |
| 2024-06-08T02:53:00+00:00 | 77.43 | 70.31 | 2.26 | 74.82 | 2.61 | 1 | No |
| 2024-06-08T02:56:00+00:00 | 78.78 | 70.22 | 2.40 | 75.03 | 3.75 | 1 | No |
| 2024-06-08T03:00:00+00:00 | 79.52 | 70.36 | 2.56 | 75.47 | 4.05 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
