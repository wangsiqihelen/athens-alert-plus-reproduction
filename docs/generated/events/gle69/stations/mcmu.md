# GLE69 · MCMU

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.0% | 99.0% |
| Complete-baseline coverage | 68.4% | 68.4% |
| Maximum consecutive exceedances | 12 | 12 |
| First Station Alert | 2005-01-20T06:51:00+00:00 | 2005-01-20T06:51:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6387.40 | 6387.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 MCMU station evidence](../../../assets/gle69/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T06:51:00+00:00 | 1087.96 | 226.99 | 3.01 | 233.01 | 854.95 | 3 | Yes |
| 2005-01-20T06:52:00+00:00 | 2755.23 | 226.95 | 2.97 | 232.88 | 2522.35 | 4 | No |
| 2005-01-20T06:53:00+00:00 | 5002.11 | 226.84 | 3.03 | 232.89 | 4769.22 | 5 | No |
| 2005-01-20T06:54:00+00:00 | 6620.28 | 226.83 | 3.02 | 232.88 | 6387.40 | 6 | No |
| 2005-01-20T06:55:00+00:00 | 6570.46 | 227.19 | 4.51 | 236.21 | 6334.25 | 7 | No |
| 2005-01-20T06:56:00+00:00 | 5672.15 | 230.97 | 29.86 | 290.70 | 5381.45 | 8 | No |
| 2005-01-20T06:57:00+00:00 | 4927.16 | 245.34 | 114.58 | 474.51 | 4452.65 | 9 | No |
| 2005-01-20T06:58:00+00:00 | 3974.90 | 287.52 | 343.63 | 974.79 | 3000.11 | 10 | No |
| 2005-01-20T06:59:00+00:00 | 3310.31 | 367.10 | 698.80 | 1764.69 | 1545.62 | 11 | No |
| 2005-01-20T07:00:00+00:00 | 2755.26 | 473.60 | 1067.34 | 2608.28 | 146.98 | 12 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
