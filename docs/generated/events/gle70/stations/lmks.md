# GLE70 · LMKS

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 12 | 12 |
| First Station Alert | 2006-12-13T02:55:00+00:00 | 2006-12-13T02:55:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 43.46 | 43.46 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 LMKS station evidence](../../../assets/gle70/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T02:55:00+00:00 | 473.55 | 443.30 | 3.58 | 452.25 | 21.30 | 3 | Yes |
| 2006-12-13T02:56:00+00:00 | 496.72 | 443.53 | 3.89 | 453.26 | 43.46 | 4 | No |
| 2006-12-13T02:57:00+00:00 | 495.83 | 443.68 | 3.93 | 453.50 | 42.33 | 5 | No |
| 2006-12-13T02:58:00+00:00 | 491.07 | 443.78 | 4.07 | 453.94 | 37.12 | 6 | No |
| 2006-12-13T02:59:00+00:00 | 497.05 | 444.02 | 4.56 | 455.42 | 41.63 | 7 | No |
| 2006-12-13T03:00:00+00:00 | 497.60 | 444.58 | 5.70 | 458.84 | 38.76 | 8 | No |
| 2006-12-13T03:01:00+00:00 | 497.13 | 445.10 | 6.81 | 462.13 | 35.01 | 9 | No |
| 2006-12-13T03:02:00+00:00 | 483.68 | 446.00 | 9.52 | 469.80 | 13.88 | 10 | No |
| 2006-12-13T03:03:00+00:00 | 480.68 | 446.90 | 11.47 | 475.58 | 5.10 | 11 | No |
| 2006-12-13T03:04:00+00:00 | 483.32 | 447.66 | 12.81 | 479.68 | 3.64 | 12 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
