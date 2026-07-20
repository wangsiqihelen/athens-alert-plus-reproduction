# GLE72 · BKSN

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.21 | -0.21 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 BKSN station evidence](../../../assets/gle72/stations/bksn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:18:00+00:00 | 127.58 | 122.80 | 2.80 | 129.81 | -2.23 | 0 | No |
| 2017-09-10T16:27:00+00:00 | 129.67 | 122.99 | 2.77 | 129.91 | -0.24 | 0 | No |
| 2017-09-10T16:47:00+00:00 | 127.04 | 123.06 | 2.58 | 129.51 | -2.46 | 0 | No |
| 2017-09-10T16:53:00+00:00 | 127.16 | 123.13 | 2.59 | 129.59 | -2.43 | 0 | No |
| 2017-09-10T17:01:00+00:00 | 128.75 | 123.34 | 2.56 | 129.74 | -0.99 | 0 | No |
| 2017-09-10T17:13:00+00:00 | 128.41 | 123.48 | 2.51 | 129.76 | -1.35 | 0 | No |
| 2017-09-10T17:37:00+00:00 | 126.89 | 123.38 | 2.39 | 129.36 | -2.47 | 0 | No |
| 2017-09-10T17:38:00+00:00 | 129.18 | 123.35 | 2.42 | 129.39 | -0.21 | 0 | No |
| 2017-09-10T17:40:00+00:00 | 127.00 | 123.21 | 2.41 | 129.24 | -2.24 | 0 | No |
| 2017-09-10T17:51:00+00:00 | 128.62 | 123.44 | 2.47 | 129.62 | -1.00 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
