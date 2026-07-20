# GLE70 · APTY

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T02:54:00+00:00 | 2006-12-13T02:54:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 95.09 | 95.09 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 APTY station evidence](../../../assets/gle70/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T02:59:00+00:00 | 272.60 | 173.32 | 4.05 | 183.45 | 89.15 | 8 | No |
| 2006-12-13T03:00:00+00:00 | 278.90 | 173.91 | 5.94 | 188.75 | 90.15 | 9 | No |
| 2006-12-13T03:01:00+00:00 | 287.90 | 174.67 | 8.42 | 195.71 | 92.19 | 10 | No |
| 2006-12-13T03:02:00+00:00 | 298.80 | 175.69 | 11.21 | 203.71 | 95.09 | 11 | No |
| 2006-12-13T03:03:00+00:00 | 301.50 | 177.12 | 15.23 | 215.18 | 86.32 | 12 | No |
| 2006-12-13T03:04:00+00:00 | 310.70 | 178.56 | 18.67 | 225.23 | 85.47 | 13 | No |
| 2006-12-13T03:05:00+00:00 | 314.70 | 180.24 | 22.25 | 235.85 | 78.85 | 14 | No |
| 2006-12-13T03:06:00+00:00 | 320.70 | 182.06 | 25.58 | 246.02 | 74.68 | 15 | No |
| 2006-12-13T03:07:00+00:00 | 317.80 | 183.95 | 28.98 | 256.39 | 61.41 | 16 | No |
| 2006-12-13T03:08:00+00:00 | 315.60 | 186.10 | 32.48 | 267.31 | 48.29 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
