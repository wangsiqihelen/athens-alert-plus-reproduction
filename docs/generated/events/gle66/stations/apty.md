# GLE66 · APTY

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 7.04 | 7.04 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 APTY station evidence](../../../assets/gle66/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:34:00+00:00 | 125.00 | 118.93 | 2.05 | 124.05 | 0.95 | 1 | No |
| 2003-10-29T18:37:00+00:00 | 125.80 | 119.15 | 2.04 | 124.25 | 1.55 | 1 | No |
| 2003-10-29T18:42:00+00:00 | 126.40 | 119.42 | 2.10 | 124.68 | 1.72 | 1 | No |
| 2003-10-29T19:03:00+00:00 | 129.00 | 120.94 | 2.40 | 126.93 | 2.07 | 1 | No |
| 2003-10-29T20:41:00+00:00 | 132.10 | 125.41 | 2.10 | 130.66 | 1.44 | 1 | No |
| 2003-10-29T21:55:00+00:00 | 132.60 | 123.66 | 2.30 | 129.42 | 3.18 | 2 | No |
| 2003-10-29T22:03:00+00:00 | 132.80 | 124.38 | 2.73 | 131.20 | 1.60 | 1 | No |
| 2003-10-29T22:04:00+00:00 | 138.50 | 124.51 | 2.78 | 131.46 | 7.04 | 2 | No |
| 2003-10-29T22:08:00+00:00 | 133.70 | 124.91 | 2.81 | 131.94 | 1.76 | 1 | No |
| 2003-10-29T22:09:00+00:00 | 132.70 | 125.08 | 2.97 | 132.51 | 0.19 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
