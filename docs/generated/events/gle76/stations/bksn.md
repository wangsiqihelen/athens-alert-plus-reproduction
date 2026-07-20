# GLE76 · BKSN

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
| Maximum excess above threshold | -0.14 | -0.14 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 BKSN station evidence](../../../assets/gle76/stations/bksn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:21:00+00:00 | 114.18 | 111.12 | 1.79 | 115.59 | -1.41 | 0 | No |
| 2024-11-21T18:37:00+00:00 | 114.95 | 111.37 | 1.71 | 115.64 | -0.69 | 0 | No |
| 2024-11-21T18:45:00+00:00 | 114.65 | 111.15 | 1.77 | 115.58 | -0.92 | 0 | No |
| 2024-11-21T19:09:00+00:00 | 115.68 | 110.67 | 2.06 | 115.82 | -0.14 | 0 | No |
| 2024-11-21T19:16:00+00:00 | 114.73 | 110.65 | 2.14 | 116.01 | -1.28 | 0 | No |
| 2024-11-21T19:32:00+00:00 | 115.69 | 110.63 | 2.17 | 116.06 | -0.37 | 0 | No |
| 2024-11-21T19:43:00+00:00 | 114.56 | 110.82 | 2.17 | 116.24 | -1.68 | 0 | No |
| 2024-11-21T19:54:00+00:00 | 115.52 | 110.76 | 2.26 | 116.42 | -0.90 | 0 | No |
| 2024-11-21T19:58:00+00:00 | 115.98 | 110.59 | 2.27 | 116.25 | -0.28 | 0 | No |
| 2024-11-21T20:00:00+00:00 | 115.78 | 110.72 | 2.35 | 116.59 | -0.81 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
