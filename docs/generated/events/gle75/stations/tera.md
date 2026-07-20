# GLE75 · TERA

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.28 | -0.28 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 TERA station evidence](../../../assets/gle75/stations/tera.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:03:00+00:00 | 111.24 | 107.47 | 1.65 | 111.59 | -0.34 | 0 | No |
| 2024-06-08T02:07:00+00:00 | 110.94 | 107.47 | 1.69 | 111.70 | -0.77 | 0 | No |
| 2024-06-08T02:10:00+00:00 | 111.02 | 107.54 | 1.72 | 111.83 | -0.81 | 0 | No |
| 2024-06-08T02:23:00+00:00 | 111.44 | 107.65 | 1.72 | 111.94 | -0.51 | 0 | No |
| 2024-06-08T02:26:00+00:00 | 111.02 | 107.60 | 1.72 | 111.89 | -0.87 | 0 | No |
| 2024-06-08T02:44:00+00:00 | 111.21 | 107.83 | 1.70 | 112.09 | -0.87 | 0 | No |
| 2024-06-08T03:08:00+00:00 | 111.49 | 107.80 | 1.83 | 112.38 | -0.89 | 0 | No |
| 2024-06-08T03:16:00+00:00 | 111.27 | 107.58 | 1.86 | 112.24 | -0.97 | 0 | No |
| 2024-06-08T03:25:00+00:00 | 111.76 | 107.59 | 1.96 | 112.48 | -0.72 | 0 | No |
| 2024-06-08T03:44:00+00:00 | 112.25 | 107.57 | 1.98 | 112.53 | -0.28 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
