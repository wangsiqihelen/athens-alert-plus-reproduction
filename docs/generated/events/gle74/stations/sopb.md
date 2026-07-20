# GLE74 · SOPB

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2024-05-11T02:07:00+00:00 | 2024-05-11T02:08:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 2.90 | 2.89 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 SOPB station evidence](../../../assets/gle74/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T02:01:00+00:00 | 114.28 | 110.28 | 1.34 | 113.63 | 0.65 | 1 | No |
| 2024-05-11T02:06:00+00:00 | 114.11 | 110.55 | 1.37 | 113.98 | 0.13 | 2 | No |
| 2024-05-11T02:07:00+00:00 | 115.77 | 110.61 | 1.46 | 114.25 | 1.52 | 3 | Yes |
| 2024-05-11T02:20:00+00:00 | 116.34 | 111.36 | 1.86 | 116.02 | 0.32 | 2 | No |
| 2024-05-11T02:23:00+00:00 | 117.38 | 111.56 | 1.94 | 116.42 | 0.96 | 1 | No |
| 2024-05-11T02:24:00+00:00 | 117.58 | 111.61 | 1.96 | 116.52 | 1.06 | 2 | No |
| 2024-05-11T02:28:00+00:00 | 118.48 | 112.04 | 2.06 | 117.20 | 1.28 | 1 | No |
| 2024-05-11T02:34:00+00:00 | 121.78 | 112.70 | 2.47 | 118.88 | 2.90 | 2 | No |
| 2024-05-11T02:35:00+00:00 | 119.19 | 112.80 | 2.49 | 119.02 | 0.17 | 3 | Yes |
| 2024-05-11T02:36:00+00:00 | 119.42 | 112.91 | 2.56 | 119.31 | 0.11 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
