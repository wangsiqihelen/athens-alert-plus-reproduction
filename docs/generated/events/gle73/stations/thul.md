# GLE73 · THUL

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.68 | 1.69 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 THUL station evidence](../../../assets/gle73/stations/thul.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:35:00+00:00 | 131.94 | 128.89 | 1.37 | 131.63 | 0.31 | 1 | No |
| 2021-10-28T15:39:00+00:00 | 132.44 | 128.96 | 1.36 | 131.69 | 0.75 | 1 | No |
| 2021-10-28T16:07:00+00:00 | 133.16 | 129.33 | 1.36 | 132.06 | 1.10 | 1 | No |
| 2021-10-28T16:28:00+00:00 | 132.67 | 129.40 | 1.41 | 132.22 | 0.45 | 1 | No |
| 2021-10-28T16:33:00+00:00 | 132.77 | 129.59 | 1.47 | 132.52 | 0.25 | 1 | No |
| 2021-10-28T16:34:00+00:00 | 133.33 | 129.63 | 1.52 | 132.67 | 0.66 | 2 | No |
| 2021-10-28T16:39:00+00:00 | 133.52 | 129.81 | 1.53 | 132.88 | 0.64 | 1 | No |
| 2021-10-28T16:51:00+00:00 | 135.09 | 130.12 | 1.64 | 133.41 | 1.68 | 1 | No |
| 2021-10-28T16:52:00+00:00 | 135.08 | 130.15 | 1.65 | 133.46 | 1.62 | 2 | No |
| 2021-10-28T17:12:00+00:00 | 134.76 | 130.89 | 1.69 | 134.28 | 0.48 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
