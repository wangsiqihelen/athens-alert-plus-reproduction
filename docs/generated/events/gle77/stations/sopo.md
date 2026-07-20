# GLE77 · SOPO

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:14:00+00:00 | 2025-11-11T10:15:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 167.04 | 167.09 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 SOPO station evidence](../../../assets/gle77/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:19:00+00:00 | 373.71 | 234.93 | 3.83 | 244.51 | 129.20 | 8 | No |
| 2025-11-11T10:20:00+00:00 | 393.25 | 235.30 | 5.22 | 248.35 | 144.90 | 9 | No |
| 2025-11-11T10:21:00+00:00 | 413.52 | 236.18 | 7.88 | 255.87 | 157.65 | 10 | No |
| 2025-11-11T10:22:00+00:00 | 428.12 | 237.20 | 11.26 | 265.34 | 162.78 | 11 | No |
| 2025-11-11T10:23:00+00:00 | 442.23 | 238.75 | 15.98 | 278.71 | 163.52 | 12 | No |
| 2025-11-11T10:24:00+00:00 | 460.76 | 240.62 | 21.24 | 293.72 | 167.04 | 13 | No |
| 2025-11-11T10:25:00+00:00 | 463.00 | 242.88 | 27.31 | 311.16 | 151.84 | 14 | No |
| 2025-11-11T10:26:00+00:00 | 478.06 | 245.54 | 33.47 | 329.23 | 148.83 | 15 | No |
| 2025-11-11T10:27:00+00:00 | 490.24 | 248.55 | 39.84 | 348.14 | 142.10 | 16 | No |
| 2025-11-11T10:28:00+00:00 | 502.69 | 251.85 | 46.01 | 366.87 | 135.82 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
