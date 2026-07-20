# GLE62 · ESOI

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.09 | 4.09 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 ESOI station evidence](../../../assets/gle62/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T13:23:00+00:00 | 177.44 | 170.91 | 2.39 | 176.89 | 0.55 | 1 | No |
| 2001-11-04T13:57:00+00:00 | 178.43 | 171.12 | 2.40 | 177.12 | 1.31 | 1 | No |
| 2001-11-04T14:00:00+00:00 | 177.20 | 171.13 | 2.37 | 177.07 | 0.13 | 1 | No |
| 2001-11-04T14:02:00+00:00 | 177.69 | 171.27 | 2.46 | 177.42 | 0.27 | 1 | No |
| 2001-11-04T14:53:00+00:00 | 182.60 | 171.51 | 2.80 | 178.51 | 4.09 | 1 | No |
| 2001-11-04T18:08:00+00:00 | 177.92 | 170.38 | 2.86 | 177.54 | 0.38 | 1 | No |
| 2001-11-04T20:55:00+00:00 | 176.21 | 170.15 | 2.08 | 175.34 | 0.87 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
