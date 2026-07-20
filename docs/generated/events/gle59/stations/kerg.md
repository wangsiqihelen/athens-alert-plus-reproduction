# GLE59 · KERG

[← Back to the GLE59 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2000-07-14T10:37:00+00:00 | 2000-07-14T10:37:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 30.77 | 30.77 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2000-07-14T10:37:00+00:00`.

## Time-series evidence

![GLE59 KERG station evidence](../../../assets/gle59/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2000-07-14T10:42:00+00:00 | 209.36 | 184.75 | 2.62 | 191.31 | 18.05 | 8 | No |
| 2000-07-14T10:43:00+00:00 | 215.40 | 184.95 | 3.05 | 192.58 | 22.83 | 9 | No |
| 2000-07-14T10:44:00+00:00 | 218.88 | 185.10 | 3.40 | 193.59 | 25.29 | 10 | No |
| 2000-07-14T10:45:00+00:00 | 219.57 | 185.37 | 4.02 | 195.42 | 24.16 | 11 | No |
| 2000-07-14T10:46:00+00:00 | 221.43 | 185.67 | 4.61 | 197.20 | 24.23 | 12 | No |
| 2000-07-14T10:47:00+00:00 | 231.39 | 186.15 | 5.79 | 200.62 | 30.77 | 13 | No |
| 2000-07-14T10:48:00+00:00 | 227.91 | 186.55 | 6.52 | 202.84 | 25.07 | 14 | No |
| 2000-07-14T10:49:00+00:00 | 230.69 | 187.07 | 7.50 | 205.81 | 24.88 | 15 | No |
| 2000-07-14T10:50:00+00:00 | 230.46 | 187.61 | 8.55 | 208.97 | 21.49 | 16 | No |
| 2000-07-14T10:51:00+00:00 | 233.93 | 188.27 | 9.43 | 211.84 | 22.09 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
