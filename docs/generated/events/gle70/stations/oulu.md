# GLE70 · OULU

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T02:53:00+00:00 | 2006-12-13T02:53:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 79.58 | 79.58 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 OULU station evidence](../../../assets/gle70/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T02:58:00+00:00 | 173.59 | 106.31 | 2.83 | 111.97 | 61.63 | 8 | No |
| 2006-12-13T02:59:00+00:00 | 184.66 | 106.57 | 3.53 | 113.63 | 71.03 | 9 | No |
| 2006-12-13T03:00:00+00:00 | 196.72 | 107.07 | 5.04 | 117.14 | 79.58 | 10 | No |
| 2006-12-13T03:01:00+00:00 | 194.86 | 107.69 | 6.62 | 120.93 | 73.93 | 11 | No |
| 2006-12-13T03:02:00+00:00 | 202.16 | 108.51 | 9.03 | 126.57 | 75.60 | 12 | No |
| 2006-12-13T03:03:00+00:00 | 204.32 | 109.40 | 11.43 | 132.26 | 72.06 | 13 | No |
| 2006-12-13T03:04:00+00:00 | 211.11 | 110.52 | 14.11 | 138.74 | 72.38 | 14 | No |
| 2006-12-13T03:05:00+00:00 | 219.44 | 111.81 | 17.04 | 145.89 | 73.55 | 15 | No |
| 2006-12-13T03:06:00+00:00 | 208.84 | 113.27 | 20.25 | 153.78 | 55.06 | 16 | No |
| 2006-12-13T03:07:00+00:00 | 202.39 | 114.73 | 22.81 | 160.35 | 42.04 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
