# GLE76 · YKTK

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.50 | 2.50 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 YKTK station evidence](../../../assets/gle76/stations/yktk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:13:00+00:00 | 200.67 | 193.15 | 2.72 | 199.96 | 0.71 | 1 | No |
| 2024-11-21T18:23:00+00:00 | 200.93 | 193.24 | 2.67 | 199.91 | 1.02 | 1 | No |
| 2024-11-21T18:25:00+00:00 | 202.40 | 193.16 | 2.69 | 199.90 | 2.50 | 1 | No |
| 2024-11-21T18:29:00+00:00 | 201.73 | 193.31 | 2.88 | 200.52 | 1.22 | 1 | No |
| 2024-11-21T18:32:00+00:00 | 202.00 | 193.37 | 3.10 | 201.11 | 0.89 | 1 | No |
| 2024-11-21T18:57:00+00:00 | 203.60 | 194.80 | 3.26 | 202.95 | 0.65 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
