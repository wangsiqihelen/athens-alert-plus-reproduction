# GLE71 · THUL

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Alert** |
| Measurement coverage | 99.8% | 100.0% |
| Complete-baseline coverage | 85.5% | 100.0% |
| Maximum consecutive exceedances | 0 | 3 |
| First Station Alert | None | 2012-05-17T02:12:00+00:00 |
| Station Alert starts | 0 | 1 |
| Maximum excess above threshold | -7.01 | 5.09 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 THUL station evidence](../../../assets/gle71/stations/thul.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:38:00+00:00 | 222.70 | 211.30 | 11.96 | 235.23 | -12.53 | 0 | No |
| 2012-05-16T23:46:00+00:00 | 220.98 | 211.00 | 11.98 | 234.95 | -13.97 | 0 | No |
| 2012-05-17T02:02:00+00:00 | 221.91 | 212.29 | 12.23 | 236.76 | -14.85 | 0 | No |
| 2012-05-17T02:10:00+00:00 | 226.79 | 212.39 | 12.16 | 236.70 | -9.91 | 0 | No |
| 2012-05-17T02:11:00+00:00 | 220.87 | 212.45 | 12.16 | 236.77 | -15.90 | 0 | No |
| 2012-05-17T02:13:00+00:00 | 222.84 | 212.45 | 12.15 | 236.76 | -13.92 | 0 | No |
| 2012-05-17T02:15:00+00:00 | 221.59 | 212.59 | 12.19 | 236.97 | -15.38 | 0 | No |
| 2012-05-17T02:20:00+00:00 | 231.23 | 213.30 | 12.47 | 238.24 | -7.01 | 0 | No |
| 2012-05-17T02:22:00+00:00 | 227.15 | 213.55 | 12.54 | 238.62 | -11.47 | 0 | No |
| 2012-05-17T02:36:00+00:00 | 225.44 | 215.34 | 12.85 | 241.05 | -15.61 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
