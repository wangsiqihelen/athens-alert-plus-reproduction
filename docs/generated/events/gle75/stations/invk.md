# GLE75 · INVK

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.18 | 2.17 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 INVK station evidence](../../../assets/gle75/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:01:00+00:00 | 180.84 | 175.01 | 2.47 | 179.95 | 0.89 | 1 | No |
| 2024-06-08T02:02:00+00:00 | 181.67 | 175.00 | 2.47 | 179.95 | 1.72 | 2 | No |
| 2024-06-08T02:04:00+00:00 | 179.88 | 174.83 | 2.51 | 179.84 | 0.04 | 1 | No |
| 2024-06-08T03:14:00+00:00 | 182.15 | 175.87 | 2.37 | 180.62 | 1.53 | 1 | No |
| 2024-06-08T03:17:00+00:00 | 182.64 | 175.95 | 2.26 | 180.46 | 2.18 | 1 | No |
| 2024-06-08T03:56:00+00:00 | 183.62 | 176.59 | 2.64 | 181.87 | 1.75 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
