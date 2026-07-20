# GLE69 · APTY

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
| Maximum excess above threshold | 236.56 | 236.56 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 APTY station evidence](../../../assets/gle69/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T07:00:00+00:00 | 404.80 | 151.38 | 7.45 | 170.01 | 234.79 | 8 | No |
| 2005-01-20T07:01:00+00:00 | 425.00 | 152.95 | 14.20 | 188.44 | 236.56 | 9 | No |
| 2005-01-20T07:02:00+00:00 | 432.10 | 155.33 | 22.96 | 212.73 | 219.37 | 10 | No |
| 2005-01-20T07:03:00+00:00 | 433.70 | 158.45 | 32.99 | 240.92 | 192.78 | 11 | No |
| 2005-01-20T07:04:00+00:00 | 446.30 | 162.12 | 42.88 | 269.31 | 176.99 | 12 | No |
| 2005-01-20T07:05:00+00:00 | 438.80 | 166.05 | 51.69 | 295.26 | 143.54 | 13 | No |
| 2005-01-20T07:06:00+00:00 | 431.90 | 170.26 | 60.14 | 320.60 | 111.30 | 14 | No |
| 2005-01-20T07:07:00+00:00 | 416.40 | 174.83 | 68.47 | 346.01 | 70.39 | 15 | No |
| 2005-01-20T07:08:00+00:00 | 409.90 | 179.61 | 75.98 | 369.55 | 40.35 | 16 | No |
| 2005-01-20T07:09:00+00:00 | 403.00 | 184.35 | 82.63 | 390.93 | 12.07 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
