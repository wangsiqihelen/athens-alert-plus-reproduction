# GLE77 · SOPB

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:15:00+00:00 | 2025-11-11T10:16:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 104.08 | 103.99 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 SOPB station evidence](../../../assets/gle77/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:20:00+00:00 | 210.27 | 110.84 | 2.64 | 117.43 | 92.84 | 8 | No |
| 2025-11-11T10:21:00+00:00 | 217.50 | 111.29 | 4.22 | 121.84 | 95.66 | 9 | No |
| 2025-11-11T10:22:00+00:00 | 228.83 | 111.94 | 6.47 | 128.11 | 100.72 | 10 | No |
| 2025-11-11T10:23:00+00:00 | 238.08 | 112.77 | 9.03 | 135.34 | 102.74 | 11 | No |
| 2025-11-11T10:24:00+00:00 | 248.60 | 113.88 | 12.25 | 144.52 | 104.08 | 12 | No |
| 2025-11-11T10:25:00+00:00 | 252.80 | 115.23 | 15.87 | 154.91 | 97.89 | 13 | No |
| 2025-11-11T10:26:00+00:00 | 263.36 | 116.88 | 20.05 | 167.00 | 96.36 | 14 | No |
| 2025-11-11T10:27:00+00:00 | 272.21 | 118.66 | 23.87 | 178.33 | 93.88 | 15 | No |
| 2025-11-11T10:28:00+00:00 | 274.49 | 120.63 | 27.75 | 190.02 | 84.47 | 16 | No |
| 2025-11-11T10:29:00+00:00 | 287.30 | 122.77 | 31.58 | 201.73 | 85.57 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
