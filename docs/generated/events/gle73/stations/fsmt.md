# GLE73 · FSMT

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2021-10-28T16:10:00+00:00 | 2021-10-28T16:07:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.01 | 6.78 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 FSMT station evidence](../../../assets/gle73/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:58:00+00:00 | 232.98 | 227.80 | 2.34 | 232.48 | 0.50 | 2 | No |
| 2021-10-28T16:04:00+00:00 | 236.38 | 228.17 | 2.35 | 232.86 | 3.52 | 1 | No |
| 2021-10-28T16:09:00+00:00 | 234.70 | 228.36 | 2.37 | 233.10 | 1.60 | 2 | No |
| 2021-10-28T16:10:00+00:00 | 237.63 | 228.55 | 2.55 | 233.65 | 3.98 | 3 | Yes |
| 2021-10-28T16:13:00+00:00 | 241.29 | 228.80 | 2.74 | 234.28 | 7.01 | 1 | No |
| 2021-10-28T16:14:00+00:00 | 236.56 | 228.87 | 2.83 | 234.53 | 2.03 | 2 | No |
| 2021-10-28T16:15:00+00:00 | 237.87 | 228.95 | 2.92 | 234.79 | 3.08 | 3 | No |
| 2021-10-28T16:18:00+00:00 | 239.83 | 229.17 | 3.19 | 235.56 | 4.27 | 1 | No |
| 2021-10-28T16:24:00+00:00 | 242.64 | 230.14 | 4.07 | 238.28 | 4.36 | 1 | No |
| 2021-10-28T16:38:00+00:00 | 244.62 | 232.57 | 4.62 | 241.81 | 2.81 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
