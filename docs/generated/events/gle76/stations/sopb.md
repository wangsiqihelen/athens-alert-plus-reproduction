# GLE76 · SOPB

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.67 | 1.62 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 SOPB station evidence](../../../assets/gle76/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:25:00+00:00 | 126.72 | 121.56 | 1.39 | 125.05 | 1.67 | 1 | No |
| 2024-11-21T18:39:00+00:00 | 126.12 | 121.96 | 1.59 | 125.92 | 0.20 | 1 | No |
| 2024-11-21T18:41:00+00:00 | 127.26 | 121.93 | 1.59 | 125.90 | 1.36 | 1 | No |
| 2024-11-21T18:42:00+00:00 | 126.47 | 121.99 | 1.58 | 125.93 | 0.54 | 2 | No |
| 2024-11-21T18:46:00+00:00 | 126.73 | 122.17 | 1.67 | 126.35 | 0.38 | 1 | No |
| 2024-11-21T18:49:00+00:00 | 127.82 | 122.43 | 1.86 | 127.08 | 0.74 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
