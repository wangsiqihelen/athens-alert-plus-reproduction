# GLE73 · OULU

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
| Maximum excess above threshold | 1.78 | 1.78 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 OULU station evidence](../../../assets/gle73/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T16:02:00+00:00 | 117.42 | 111.91 | 1.93 | 115.77 | 1.64 | 1 | No |
| 2021-10-28T16:22:00+00:00 | 116.67 | 112.43 | 2.01 | 116.44 | 0.23 | 1 | No |
| 2021-10-28T16:43:00+00:00 | 117.81 | 112.90 | 2.06 | 117.02 | 0.79 | 1 | No |
| 2021-10-28T16:48:00+00:00 | 117.44 | 112.98 | 2.06 | 117.10 | 0.35 | 1 | No |
| 2021-10-28T17:41:00+00:00 | 119.79 | 114.14 | 1.94 | 118.01 | 1.78 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
