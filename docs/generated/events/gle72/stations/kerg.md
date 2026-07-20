# GLE72 · KERG

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 95.6% | 95.6% |
| Complete-baseline coverage | 84.6% | 84.6% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.92 | 4.92 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `2017-09-10T16:53:00+00:00`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 KERG station evidence](../../../assets/gle72/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:28:00+00:00 | 234.02 | 224.84 | 2.66 | 231.48 | 2.53 | 1 | No |
| 2017-09-10T16:37:00+00:00 | 232.95 | 225.04 | 2.85 | 232.16 | 0.79 | 1 | No |
| 2017-09-10T16:42:00+00:00 | 232.48 | 225.01 | 2.81 | 232.03 | 0.46 | 1 | No |
| 2017-09-10T16:44:00+00:00 | 232.48 | 225.18 | 2.85 | 232.30 | 0.18 | 1 | No |
| 2017-09-10T16:47:00+00:00 | 235.73 | 225.24 | 2.77 | 232.16 | 3.57 | 1 | No |
| 2017-09-10T16:51:00+00:00 | 237.68 | 225.33 | 2.97 | 232.76 | 4.92 | 1 | No |
| 2017-09-10T16:53:00+00:00 | 236.79 | 225.59 | 3.27 | 233.77 | 3.02 | 1 | No |
| 2017-09-10T16:56:00+00:00 | 235.49 | 225.90 | 3.44 | 234.51 | 0.98 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
