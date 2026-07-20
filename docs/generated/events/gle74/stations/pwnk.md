# GLE74 · PWNK

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 6.17 | 6.19 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 PWNK station evidence](../../../assets/gle74/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:38:00+00:00 | 191.74 | 180.92 | 3.68 | 188.28 | 3.46 | 1 | No |
| 2024-05-11T02:14:00+00:00 | 189.99 | 182.22 | 3.30 | 188.81 | 1.18 | 1 | No |
| 2024-05-11T02:24:00+00:00 | 190.79 | 182.30 | 3.44 | 189.18 | 1.61 | 1 | No |
| 2024-05-11T02:40:00+00:00 | 192.68 | 182.32 | 3.95 | 190.22 | 2.46 | 1 | No |
| 2024-05-11T02:43:00+00:00 | 193.65 | 182.49 | 4.02 | 190.53 | 3.12 | 1 | No |
| 2024-05-11T02:45:00+00:00 | 196.21 | 182.36 | 3.84 | 190.04 | 6.17 | 1 | No |
| 2024-05-11T02:51:00+00:00 | 194.03 | 183.04 | 4.63 | 192.30 | 1.73 | 1 | No |
| 2024-05-11T03:00:00+00:00 | 196.79 | 183.84 | 4.95 | 193.74 | 3.05 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
