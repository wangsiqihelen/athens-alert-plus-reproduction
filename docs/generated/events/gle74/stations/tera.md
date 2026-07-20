# GLE74 · TERA

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.24 | -0.24 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 TERA station evidence](../../../assets/gle74/stations/tera.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:58:00+00:00 | 102.38 | 97.95 | 2.07 | 103.12 | -0.74 | 0 | No |
| 2024-05-11T02:07:00+00:00 | 102.53 | 98.08 | 2.05 | 103.21 | -0.68 | 0 | No |
| 2024-05-11T02:09:00+00:00 | 102.88 | 98.02 | 2.04 | 103.12 | -0.24 | 0 | No |
| 2024-05-11T02:13:00+00:00 | 101.93 | 98.18 | 2.13 | 103.49 | -1.57 | 0 | No |
| 2024-05-11T02:14:00+00:00 | 102.18 | 98.23 | 2.10 | 103.47 | -1.30 | 0 | No |
| 2024-05-11T02:32:00+00:00 | 103.13 | 98.52 | 2.23 | 104.10 | -0.97 | 0 | No |
| 2024-05-11T02:53:00+00:00 | 102.58 | 99.25 | 1.86 | 103.91 | -1.33 | 0 | No |
| 2024-05-11T03:07:00+00:00 | 103.08 | 99.51 | 1.66 | 103.65 | -0.58 | 0 | No |
| 2024-05-11T03:09:00+00:00 | 102.27 | 99.55 | 1.59 | 103.53 | -1.26 | 0 | No |
| 2024-05-11T03:14:00+00:00 | 102.72 | 99.46 | 1.74 | 103.80 | -1.08 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
