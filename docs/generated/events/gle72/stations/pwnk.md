# GLE72 · PWNK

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
| Maximum excess above threshold | 5.40 | 5.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 PWNK station evidence](../../../assets/gle72/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T16:02:00+00:00 | 231.54 | 218.94 | 4.79 | 228.52 | 3.02 | 1 | No |
| 2017-09-10T16:20:00+00:00 | 231.55 | 219.60 | 5.04 | 229.67 | 1.88 | 1 | No |
| 2017-09-10T16:39:00+00:00 | 231.92 | 219.08 | 5.44 | 229.97 | 1.95 | 1 | No |
| 2017-09-10T17:03:00+00:00 | 231.00 | 220.49 | 5.10 | 230.70 | 0.30 | 1 | No |
| 2017-09-10T17:14:00+00:00 | 232.52 | 220.77 | 4.96 | 230.69 | 1.83 | 1 | No |
| 2017-09-10T17:28:00+00:00 | 235.14 | 222.47 | 4.39 | 231.26 | 3.88 | 1 | No |
| 2017-09-10T17:29:00+00:00 | 234.19 | 222.35 | 4.31 | 230.98 | 3.21 | 2 | No |
| 2017-09-10T17:32:00+00:00 | 231.90 | 222.63 | 4.19 | 231.00 | 0.90 | 1 | No |
| 2017-09-10T17:33:00+00:00 | 236.45 | 222.67 | 4.19 | 231.05 | 5.40 | 2 | No |
| 2017-09-10T17:42:00+00:00 | 237.20 | 223.96 | 4.99 | 233.95 | 3.25 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
