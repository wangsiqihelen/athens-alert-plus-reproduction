# GLE70 · KIEL

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 16 | 16 |
| First Station Alert | 2006-12-13T02:53:00+00:00 | 2006-12-13T02:53:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 45.79 | 45.79 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 KIEL station evidence](../../../assets/gle70/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T02:57:00+00:00 | 216.87 | 168.93 | 3.16 | 176.83 | 40.04 | 7 | No |
| 2006-12-13T02:58:00+00:00 | 214.35 | 169.11 | 3.53 | 177.94 | 36.41 | 8 | No |
| 2006-12-13T02:59:00+00:00 | 225.20 | 169.40 | 4.01 | 179.41 | 45.79 | 9 | No |
| 2006-12-13T03:00:00+00:00 | 224.03 | 169.83 | 5.14 | 182.69 | 41.34 | 10 | No |
| 2006-12-13T03:01:00+00:00 | 226.67 | 170.50 | 6.89 | 187.72 | 38.95 | 11 | No |
| 2006-12-13T03:02:00+00:00 | 223.60 | 171.28 | 9.04 | 193.89 | 29.71 | 12 | No |
| 2006-12-13T03:03:00+00:00 | 220.88 | 172.05 | 10.79 | 199.02 | 21.86 | 13 | No |
| 2006-12-13T03:04:00+00:00 | 220.92 | 172.74 | 12.09 | 202.97 | 17.95 | 14 | No |
| 2006-12-13T03:05:00+00:00 | 218.72 | 173.69 | 13.84 | 208.29 | 10.43 | 15 | No |
| 2006-12-13T03:06:00+00:00 | 217.55 | 174.62 | 15.27 | 212.79 | 4.76 | 16 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
