# GLE73 · SOPB

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2021-10-28T16:05:00+00:00 | 2021-10-28T16:06:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.87 | 2.85 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 SOPB station evidence](../../../assets/gle73/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:53:00+00:00 | 165.19 | 160.33 | 1.49 | 164.05 | 1.14 | 2 | No |
| 2021-10-28T15:57:00+00:00 | 165.93 | 160.49 | 1.66 | 164.63 | 1.30 | 2 | No |
| 2021-10-28T16:04:00+00:00 | 168.63 | 161.06 | 2.00 | 166.06 | 2.57 | 2 | No |
| 2021-10-28T16:05:00+00:00 | 168.98 | 161.14 | 2.00 | 166.14 | 2.84 | 3 | Yes |
| 2021-10-28T16:08:00+00:00 | 167.56 | 161.25 | 2.06 | 166.40 | 1.16 | 2 | No |
| 2021-10-28T16:11:00+00:00 | 170.03 | 161.59 | 2.55 | 167.98 | 2.05 | 1 | No |
| 2021-10-28T16:14:00+00:00 | 171.66 | 161.93 | 2.74 | 168.79 | 2.87 | 2 | No |
| 2021-10-28T16:15:00+00:00 | 169.74 | 162.04 | 2.75 | 168.91 | 0.83 | 3 | No |
| 2021-10-28T16:17:00+00:00 | 171.13 | 162.37 | 2.91 | 169.64 | 1.49 | 1 | No |
| 2021-10-28T16:18:00+00:00 | 170.56 | 162.48 | 2.97 | 169.91 | 0.65 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
