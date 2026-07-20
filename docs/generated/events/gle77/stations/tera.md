# GLE77 · TERA

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.26 | 4.26 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 TERA station evidence](../../../assets/gle77/stations/tera.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:35:00+00:00 | 103.02 | 97.97 | 1.83 | 102.55 | 0.47 | 1 | No |
| 2025-11-11T10:39:00+00:00 | 104.41 | 98.03 | 1.81 | 102.55 | 1.86 | 1 | No |
| 2025-11-11T10:49:00+00:00 | 106.67 | 98.57 | 2.14 | 103.93 | 2.75 | 1 | No |
| 2025-11-11T10:53:00+00:00 | 105.16 | 98.79 | 2.41 | 104.81 | 0.35 | 2 | No |
| 2025-11-11T10:56:00+00:00 | 107.00 | 99.04 | 2.68 | 105.73 | 1.27 | 1 | No |
| 2025-11-11T11:00:00+00:00 | 109.69 | 99.52 | 2.94 | 106.86 | 2.83 | 1 | No |
| 2025-11-11T11:01:00+00:00 | 110.02 | 99.63 | 2.97 | 107.06 | 2.95 | 2 | No |
| 2025-11-11T11:04:00+00:00 | 112.07 | 99.88 | 3.17 | 107.81 | 4.26 | 1 | No |
| 2025-11-11T11:09:00+00:00 | 112.18 | 100.69 | 3.81 | 110.20 | 1.98 | 1 | No |
| 2025-11-11T11:22:00+00:00 | 115.75 | 103.14 | 4.67 | 114.80 | 0.94 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
