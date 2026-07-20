# GLE65 · INVK

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.8% | 99.8% |
| Complete-baseline coverage | 93.1% | 93.1% |
| Maximum consecutive exceedances | 16 | 16 |
| First Station Alert | 2003-10-28T11:36:00+00:00 | 2003-10-28T11:36:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 9.98 | 9.98 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 INVK station evidence](../../../assets/gle65/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:40:00+00:00 | 179.79 | 164.10 | 3.40 | 170.90 | 8.89 | 7 | No |
| 2003-10-28T11:41:00+00:00 | 178.16 | 164.33 | 3.62 | 171.58 | 6.58 | 8 | No |
| 2003-10-28T11:42:00+00:00 | 182.25 | 164.49 | 3.89 | 172.27 | 9.98 | 9 | No |
| 2003-10-28T11:43:00+00:00 | 181.87 | 164.70 | 4.07 | 172.85 | 9.02 | 10 | No |
| 2003-10-28T11:44:00+00:00 | 182.09 | 164.90 | 4.37 | 173.63 | 8.46 | 11 | No |
| 2003-10-28T11:45:00+00:00 | 178.58 | 165.04 | 4.68 | 174.40 | 4.18 | 12 | No |
| 2003-10-28T11:46:00+00:00 | 179.78 | 165.28 | 5.05 | 175.38 | 4.40 | 13 | No |
| 2003-10-28T11:47:00+00:00 | 177.84 | 165.47 | 5.32 | 176.10 | 1.74 | 14 | No |
| 2003-10-28T11:48:00+00:00 | 183.51 | 165.87 | 5.66 | 177.19 | 6.32 | 15 | No |
| 2003-10-28T11:49:00+00:00 | 181.62 | 166.20 | 6.00 | 178.20 | 3.42 | 16 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
