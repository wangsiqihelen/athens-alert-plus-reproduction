# GLE77 · IRKT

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
| Maximum excess above threshold | 3.19 | 3.19 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 IRKT station evidence](../../../assets/gle77/stations/irkt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:24:00+00:00 | 119.00 | 113.05 | 2.04 | 118.14 | 0.86 | 1 | No |
| 2025-11-11T10:27:00+00:00 | 122.00 | 113.32 | 2.20 | 118.81 | 3.19 | 1 | No |
| 2025-11-11T10:29:00+00:00 | 120.00 | 113.47 | 2.34 | 119.32 | 0.68 | 1 | No |
| 2025-11-11T10:36:00+00:00 | 122.00 | 113.95 | 2.92 | 121.25 | 0.75 | 1 | No |
| 2025-11-11T10:43:00+00:00 | 124.00 | 114.67 | 3.36 | 123.06 | 0.94 | 1 | No |
| 2025-11-11T10:44:00+00:00 | 125.00 | 114.77 | 3.43 | 123.33 | 1.67 | 2 | No |
| 2025-11-11T10:48:00+00:00 | 126.00 | 115.27 | 3.65 | 124.39 | 1.61 | 1 | No |
| 2025-11-11T10:49:00+00:00 | 125.00 | 115.47 | 3.79 | 124.95 | 0.05 | 2 | No |
| 2025-11-11T11:27:00+00:00 | 133.00 | 122.98 | 3.37 | 131.40 | 1.60 | 1 | No |
| 2025-11-11T11:30:00+00:00 | 133.00 | 123.40 | 3.33 | 131.71 | 1.29 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
