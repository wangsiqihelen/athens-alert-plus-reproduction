# GLE72 · SOPO

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.52 | 2.74 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 SOPO station evidence](../../../assets/gle72/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:19:00+00:00 | 315.88 | 308.73 | 2.85 | 315.85 | 0.03 | 1 | No |
| 2017-09-10T16:50:00+00:00 | 320.65 | 310.53 | 3.25 | 318.66 | 1.99 | 1 | No |
| 2017-09-10T16:51:00+00:00 | 319.96 | 310.65 | 3.25 | 318.77 | 1.19 | 2 | No |
| 2017-09-10T16:54:00+00:00 | 319.59 | 310.95 | 3.43 | 319.52 | 0.07 | 1 | No |
| 2017-09-10T16:58:00+00:00 | 323.47 | 311.54 | 3.76 | 320.95 | 2.52 | 1 | No |
| 2017-09-10T16:59:00+00:00 | 321.86 | 311.57 | 3.78 | 321.03 | 0.83 | 2 | No |
| 2017-09-10T17:03:00+00:00 | 323.56 | 312.07 | 4.12 | 322.37 | 1.19 | 1 | No |
| 2017-09-10T17:10:00+00:00 | 326.04 | 313.51 | 4.78 | 325.46 | 0.58 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
