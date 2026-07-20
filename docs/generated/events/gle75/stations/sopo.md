# GLE75 · SOPO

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
| Maximum excess above threshold | 1.28 | 1.35 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 SOPO station evidence](../../../assets/gle75/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:25:00+00:00 | 268.54 | 261.72 | 2.64 | 268.32 | 0.22 | 1 | No |
| 2024-06-08T02:28:00+00:00 | 268.54 | 261.90 | 2.56 | 268.29 | 0.25 | 1 | No |
| 2024-06-08T02:30:00+00:00 | 268.39 | 261.88 | 2.59 | 268.34 | 0.05 | 1 | No |
| 2024-06-08T02:35:00+00:00 | 270.72 | 262.47 | 2.79 | 269.44 | 1.28 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
