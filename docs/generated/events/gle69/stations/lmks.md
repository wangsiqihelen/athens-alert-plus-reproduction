# GLE69 · LMKS

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2005-01-20T06:55:00+00:00 | 2005-01-20T06:55:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 66.89 | 66.89 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 LMKS station evidence](../../../assets/gle69/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T07:00:00+00:00 | 424.82 | 386.55 | 5.57 | 400.48 | 24.33 | 8 | No |
| 2005-01-20T07:01:00+00:00 | 436.40 | 386.94 | 6.54 | 403.29 | 33.11 | 9 | No |
| 2005-01-20T07:02:00+00:00 | 451.88 | 387.66 | 7.82 | 407.20 | 44.68 | 10 | No |
| 2005-01-20T07:03:00+00:00 | 468.80 | 388.08 | 8.47 | 409.27 | 59.53 | 11 | No |
| 2005-01-20T07:04:00+00:00 | 468.58 | 388.58 | 9.33 | 411.91 | 56.67 | 12 | No |
| 2005-01-20T07:05:00+00:00 | 481.62 | 389.22 | 10.20 | 414.73 | 66.89 | 13 | No |
| 2005-01-20T07:06:00+00:00 | 473.43 | 389.89 | 11.17 | 417.82 | 55.62 | 14 | No |
| 2005-01-20T07:07:00+00:00 | 462.92 | 390.53 | 12.65 | 422.16 | 40.75 | 15 | No |
| 2005-01-20T07:08:00+00:00 | 459.98 | 391.70 | 14.87 | 428.88 | 31.10 | 16 | No |
| 2005-01-20T07:09:00+00:00 | 450.42 | 393.04 | 17.89 | 437.76 | 12.66 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
