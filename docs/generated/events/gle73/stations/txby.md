# GLE73 · TXBY

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.90 | -0.90 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 TXBY station evidence](../../../assets/gle73/stations/txby.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:39:00+00:00 | 110.13 | 105.36 | 1.89 | 111.03 | -0.90 | 0 | No |
| 2021-10-28T15:40:00+00:00 | 108.80 | 105.36 | 1.89 | 111.03 | -2.23 | 0 | No |
| 2021-10-28T15:43:00+00:00 | 108.53 | 105.37 | 1.90 | 111.08 | -2.55 | 0 | No |
| 2021-10-28T15:46:00+00:00 | 109.33 | 105.44 | 2.03 | 111.53 | -2.19 | 0 | No |
| 2021-10-28T16:39:00+00:00 | 109.47 | 105.65 | 1.99 | 111.62 | -2.16 | 0 | No |
| 2021-10-28T16:44:00+00:00 | 110.27 | 105.72 | 2.00 | 111.72 | -1.45 | 0 | No |
| 2021-10-28T16:48:00+00:00 | 109.87 | 105.77 | 1.98 | 111.72 | -1.86 | 0 | No |
| 2021-10-28T16:52:00+00:00 | 110.93 | 105.89 | 2.02 | 111.96 | -1.03 | 0 | No |
| 2021-10-28T17:15:00+00:00 | 109.33 | 106.74 | 1.72 | 111.90 | -2.56 | 0 | No |
| 2021-10-28T17:27:00+00:00 | 110.13 | 107.05 | 1.61 | 111.89 | -1.76 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
