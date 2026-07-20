# GLE74 · NAIN

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.59 | 2.10 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 NAIN station evidence](../../../assets/gle74/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:38:00+00:00 | 182.55 | 173.87 | 2.84 | 180.96 | 1.59 | 1 | No |
| 2024-05-11T02:03:00+00:00 | 182.78 | 174.78 | 2.93 | 182.10 | 0.68 | 1 | No |
| 2024-05-11T02:17:00+00:00 | 183.67 | 175.54 | 3.13 | 183.38 | 0.29 | 1 | No |
| 2024-05-11T03:01:00+00:00 | 186.39 | 178.86 | 2.39 | 184.83 | 1.56 | 1 | No |
| 2024-05-11T03:02:00+00:00 | 185.23 | 178.93 | 2.48 | 185.14 | 0.09 | 2 | No |
| 2024-05-11T03:28:00+00:00 | 186.80 | 180.47 | 2.49 | 186.71 | 0.09 | 1 | No |
| 2024-05-11T03:33:00+00:00 | 187.94 | 180.71 | 2.45 | 186.83 | 1.11 | 1 | No |
| 2024-05-11T03:45:00+00:00 | 188.69 | 181.06 | 2.81 | 188.08 | 0.61 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
