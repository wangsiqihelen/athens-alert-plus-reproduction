# GLE65 · KERG

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2003-10-28T11:18:00+00:00 | 2003-10-28T11:18:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 8.71 | 8.71 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 KERG station evidence](../../../assets/gle65/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:16:00+00:00 | 195.08 | 187.69 | 2.42 | 193.74 | 1.33 | 1 | No |
| 2003-10-28T11:17:00+00:00 | 196.67 | 187.72 | 2.43 | 193.78 | 2.89 | 2 | No |
| 2003-10-28T11:18:00+00:00 | 196.87 | 187.70 | 2.42 | 193.75 | 3.12 | 3 | Yes |
| 2003-10-28T11:19:00+00:00 | 197.66 | 187.76 | 2.38 | 193.70 | 3.96 | 4 | No |
| 2003-10-28T11:21:00+00:00 | 202.24 | 187.70 | 2.33 | 193.53 | 8.71 | 1 | No |
| 2003-10-28T11:22:00+00:00 | 195.68 | 187.85 | 2.51 | 194.12 | 1.55 | 2 | No |
| 2003-10-28T11:23:00+00:00 | 195.08 | 188.05 | 2.72 | 194.85 | 0.23 | 3 | No |
| 2003-10-28T12:39:00+00:00 | 205.87 | 196.03 | 3.39 | 204.50 | 1.37 | 1 | No |
| 2003-10-28T12:40:00+00:00 | 205.06 | 196.15 | 3.42 | 204.69 | 0.37 | 2 | No |
| 2003-10-28T12:41:00+00:00 | 205.27 | 196.32 | 3.36 | 204.73 | 0.54 | 3 | Yes |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
