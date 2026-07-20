# GLE69 · FSMT

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 99.8% | 99.8% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2005-01-20T06:54:00+00:00 | 2005-01-20T06:54:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 380.15 | 380.15 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 FSMT station evidence](../../../assets/gle69/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T06:59:00+00:00 | 382.94 | 177.87 | 6.86 | 191.58 | 191.36 | 8 | No |
| 2005-01-20T07:00:00+00:00 | 465.67 | 180.38 | 20.32 | 221.01 | 244.66 | 9 | No |
| 2005-01-20T07:01:00+00:00 | 558.76 | 184.71 | 38.85 | 262.41 | 296.35 | 10 | No |
| 2005-01-20T07:02:00+00:00 | 630.31 | 189.55 | 53.54 | 296.64 | 333.67 | 11 | No |
| 2005-01-20T07:03:00+00:00 | 660.99 | 193.47 | 60.71 | 314.89 | 346.10 | 12 | No |
| 2005-01-20T07:04:00+00:00 | 701.33 | 196.56 | 64.42 | 325.39 | 375.94 | 13 | No |
| 2005-01-20T07:05:00+00:00 | 717.53 | 199.97 | 68.71 | 337.38 | 380.15 | 14 | No |
| 2005-01-20T07:06:00+00:00 | 658.91 | 204.77 | 76.72 | 358.20 | 300.71 | 15 | No |
| 2005-01-20T07:07:00+00:00 | 625.55 | 211.15 | 89.19 | 389.52 | 236.03 | 16 | No |
| 2005-01-20T07:08:00+00:00 | 615.47 | 218.71 | 104.18 | 427.07 | 188.40 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
