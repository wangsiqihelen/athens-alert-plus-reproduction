# GLE74 · THUL

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2024-05-11T03:02:00+00:00 | 2024-05-11T03:03:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.35 | 2.36 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 THUL station evidence](../../../assets/gle74/stations/thul.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T02:04:00+00:00 | 105.56 | 102.00 | 1.60 | 105.20 | 0.36 | 1 | No |
| 2024-05-11T02:24:00+00:00 | 105.82 | 102.52 | 1.25 | 105.02 | 0.80 | 1 | No |
| 2024-05-11T02:38:00+00:00 | 106.25 | 102.74 | 1.40 | 105.55 | 0.70 | 1 | No |
| 2024-05-11T02:43:00+00:00 | 106.07 | 102.75 | 1.36 | 105.47 | 0.60 | 1 | No |
| 2024-05-11T03:00:00+00:00 | 108.42 | 103.30 | 1.52 | 106.35 | 2.07 | 1 | No |
| 2024-05-11T03:01:00+00:00 | 108.75 | 103.33 | 1.53 | 106.40 | 2.35 | 2 | No |
| 2024-05-11T03:02:00+00:00 | 106.66 | 103.40 | 1.52 | 106.44 | 0.22 | 3 | Yes |
| 2024-05-11T03:03:00+00:00 | 107.34 | 103.38 | 1.51 | 106.40 | 0.94 | 4 | No |
| 2024-05-11T03:06:00+00:00 | 108.19 | 103.53 | 1.65 | 106.83 | 1.36 | 1 | No |
| 2024-05-11T03:21:00+00:00 | 109.26 | 104.37 | 1.87 | 108.12 | 1.14 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
