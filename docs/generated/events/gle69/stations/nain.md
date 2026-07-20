# GLE69 · NAIN

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 14 | 14 |
| First Station Alert | 2005-01-20T06:53:00+00:00 | 2005-01-20T06:53:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 558.99 | 558.99 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 NAIN station evidence](../../../assets/gle69/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T06:55:00+00:00 | 714.11 | 178.14 | 2.87 | 185.32 | 528.79 | 5 | No |
| 2005-01-20T06:56:00+00:00 | 743.88 | 178.04 | 2.74 | 184.89 | 558.99 | 6 | No |
| 2005-01-20T06:57:00+00:00 | 657.59 | 178.26 | 3.39 | 186.73 | 470.86 | 7 | No |
| 2005-01-20T06:58:00+00:00 | 581.49 | 179.10 | 6.85 | 196.23 | 385.26 | 8 | No |
| 2005-01-20T06:59:00+00:00 | 585.24 | 181.89 | 22.47 | 238.07 | 347.17 | 9 | No |
| 2005-01-20T07:00:00+00:00 | 558.93 | 188.01 | 52.58 | 319.46 | 239.47 | 10 | No |
| 2005-01-20T07:01:00+00:00 | 570.72 | 196.98 | 85.86 | 411.62 | 159.10 | 11 | No |
| 2005-01-20T07:02:00+00:00 | 572.44 | 206.45 | 111.09 | 484.19 | 88.25 | 12 | No |
| 2005-01-20T07:03:00+00:00 | 578.06 | 214.43 | 125.35 | 527.82 | 50.24 | 13 | No |
| 2005-01-20T07:04:00+00:00 | 556.39 | 221.22 | 133.88 | 555.91 | 0.48 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
