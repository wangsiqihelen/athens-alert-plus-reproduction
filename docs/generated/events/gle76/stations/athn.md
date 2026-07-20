# GLE76 · ATHN

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.59 | -0.59 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 ATHN station evidence](../../../assets/gle76/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:09:00+00:00 | 55.28 | 51.11 | 2.39 | 57.08 | -1.80 | 0 | No |
| 2024-11-21T18:20:00+00:00 | 55.23 | 51.37 | 2.35 | 57.24 | -2.02 | 0 | No |
| 2024-11-21T18:48:00+00:00 | 55.57 | 51.25 | 2.20 | 56.76 | -1.19 | 0 | No |
| 2024-11-21T19:00:00+00:00 | 55.29 | 51.24 | 2.05 | 56.37 | -1.08 | 0 | No |
| 2024-11-21T19:19:00+00:00 | 55.03 | 51.31 | 2.12 | 56.62 | -1.59 | 0 | No |
| 2024-11-21T19:25:00+00:00 | 56.15 | 51.29 | 2.18 | 56.74 | -0.59 | 0 | No |
| 2024-11-21T19:29:00+00:00 | 54.64 | 51.08 | 2.23 | 56.65 | -2.01 | 0 | No |
| 2024-11-21T19:58:00+00:00 | 55.87 | 51.17 | 2.17 | 56.60 | -0.73 | 0 | No |
| 2024-11-21T20:02:00+00:00 | 54.45 | 51.15 | 2.13 | 56.48 | -2.03 | 0 | No |
| 2024-11-21T20:10:00+00:00 | 55.76 | 51.12 | 2.21 | 56.65 | -0.89 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
