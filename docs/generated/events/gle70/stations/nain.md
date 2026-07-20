# GLE70 · NAIN

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T03:03:00+00:00 | 2006-12-13T03:03:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 18.90 | 18.90 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 NAIN station evidence](../../../assets/gle70/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T03:08:00+00:00 | 228.50 | 210.41 | 4.54 | 221.77 | 6.73 | 8 | No |
| 2006-12-13T03:09:00+00:00 | 238.04 | 210.77 | 4.89 | 222.99 | 15.05 | 9 | No |
| 2006-12-13T03:10:00+00:00 | 239.61 | 211.19 | 5.71 | 225.46 | 14.15 | 10 | No |
| 2006-12-13T03:11:00+00:00 | 244.48 | 211.71 | 6.55 | 228.08 | 16.40 | 11 | No |
| 2006-12-13T03:12:00+00:00 | 243.45 | 212.08 | 6.88 | 229.29 | 14.16 | 12 | No |
| 2006-12-13T03:13:00+00:00 | 247.08 | 212.51 | 7.39 | 230.99 | 16.09 | 13 | No |
| 2006-12-13T03:14:00+00:00 | 247.75 | 212.83 | 7.66 | 231.98 | 15.77 | 14 | No |
| 2006-12-13T03:15:00+00:00 | 245.31 | 213.21 | 8.32 | 234.01 | 11.30 | 15 | No |
| 2006-12-13T03:16:00+00:00 | 248.29 | 213.71 | 8.98 | 236.15 | 12.14 | 16 | No |
| 2006-12-13T03:17:00+00:00 | 245.02 | 214.31 | 9.79 | 238.78 | 6.24 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
