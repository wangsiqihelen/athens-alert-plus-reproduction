# GLE73 · KERG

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
| Maximum excess above threshold | 6.22 | 6.22 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 KERG station evidence](../../../assets/gle73/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T16:15:00+00:00 | 245.87 | 237.28 | 2.99 | 244.75 | 1.12 | 1 | No |
| 2021-10-28T16:26:00+00:00 | 246.05 | 237.48 | 3.27 | 245.66 | 0.39 | 1 | No |
| 2021-10-28T16:37:00+00:00 | 248.75 | 238.35 | 3.25 | 246.47 | 2.28 | 1 | No |
| 2021-10-28T16:49:00+00:00 | 254.14 | 239.02 | 3.56 | 247.92 | 6.22 | 1 | No |
| 2021-10-28T16:52:00+00:00 | 249.42 | 239.20 | 3.62 | 248.26 | 1.16 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
