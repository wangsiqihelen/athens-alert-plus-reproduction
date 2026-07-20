# GLE68 · MOSC

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.03 | 2.03 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 MOSC station evidence](../../../assets/gle68/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T07:38:00+00:00 | 224.32 | 215.96 | 2.97 | 223.39 | 0.93 | 1 | No |
| 2005-01-17T08:12:00+00:00 | 223.81 | 215.74 | 3.00 | 223.23 | 0.58 | 1 | No |
| 2005-01-17T08:47:00+00:00 | 224.06 | 216.71 | 2.78 | 223.67 | 0.39 | 1 | No |
| 2005-01-17T09:10:00+00:00 | 226.38 | 216.82 | 3.01 | 224.35 | 2.03 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
