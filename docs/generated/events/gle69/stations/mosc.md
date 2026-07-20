# GLE69 · MOSC

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2005-01-20T06:53:00+00:00 | 2005-01-20T06:53:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 155.97 | 155.97 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 MOSC station evidence](../../../assets/gle69/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T06:58:00+00:00 | 300.20 | 196.83 | 5.39 | 210.31 | 89.89 | 8 | No |
| 2005-01-20T06:59:00+00:00 | 331.72 | 197.64 | 8.00 | 217.62 | 114.10 | 9 | No |
| 2005-01-20T07:00:00+00:00 | 350.92 | 198.48 | 10.47 | 224.65 | 126.27 | 10 | No |
| 2005-01-20T07:01:00+00:00 | 373.38 | 199.46 | 12.65 | 231.10 | 142.28 | 11 | No |
| 2005-01-20T07:02:00+00:00 | 394.81 | 200.62 | 15.29 | 238.84 | 155.97 | 12 | No |
| 2005-01-20T07:03:00+00:00 | 395.48 | 202.00 | 18.08 | 247.21 | 148.27 | 13 | No |
| 2005-01-20T07:04:00+00:00 | 395.67 | 203.77 | 22.05 | 258.89 | 136.78 | 14 | No |
| 2005-01-20T07:05:00+00:00 | 395.56 | 206.08 | 27.50 | 274.83 | 120.73 | 15 | No |
| 2005-01-20T07:06:00+00:00 | 385.32 | 208.72 | 33.19 | 291.70 | 93.62 | 16 | No |
| 2005-01-20T07:07:00+00:00 | 372.86 | 211.68 | 39.36 | 310.09 | 62.77 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
