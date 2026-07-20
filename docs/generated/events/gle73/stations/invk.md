# GLE73 · INVK

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 5.45 | 5.43 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 INVK station evidence](../../../assets/gle73/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:44:00+00:00 | 206.51 | 200.07 | 3.00 | 206.07 | 0.44 | 1 | No |
| 2021-10-28T16:10:00+00:00 | 208.14 | 200.44 | 2.97 | 206.37 | 1.77 | 1 | No |
| 2021-10-28T16:15:00+00:00 | 208.42 | 200.53 | 3.03 | 206.59 | 1.83 | 1 | No |
| 2021-10-28T16:45:00+00:00 | 214.87 | 202.86 | 3.28 | 209.42 | 5.45 | 1 | No |
| 2021-10-28T16:48:00+00:00 | 210.72 | 203.08 | 3.09 | 209.26 | 1.46 | 1 | No |
| 2021-10-28T16:52:00+00:00 | 210.42 | 203.51 | 3.23 | 209.98 | 0.44 | 1 | No |
| 2021-10-28T16:58:00+00:00 | 212.19 | 204.01 | 3.31 | 210.64 | 1.55 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
