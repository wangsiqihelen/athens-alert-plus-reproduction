# GLE65 · FSMT

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 9 | 9 |
| First Station Alert | 2003-10-28T11:32:00+00:00 | 2003-10-28T11:32:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.54 | 7.54 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 FSMT station evidence](../../../assets/gle65/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T09:34:00+00:00 | 188.27 | 183.72 | 2.06 | 187.84 | 0.43 | 2 | No |
| 2003-10-28T11:28:00+00:00 | 187.17 | 181.32 | 2.11 | 185.55 | 1.62 | 2 | No |
| 2003-10-28T11:31:00+00:00 | 187.84 | 181.72 | 2.52 | 186.77 | 1.07 | 2 | No |
| 2003-10-28T11:32:00+00:00 | 192.32 | 181.76 | 2.54 | 186.84 | 5.48 | 3 | Yes |
| 2003-10-28T11:33:00+00:00 | 190.24 | 182.02 | 2.82 | 187.66 | 2.58 | 4 | No |
| 2003-10-28T11:34:00+00:00 | 194.22 | 182.13 | 2.89 | 187.91 | 6.31 | 5 | No |
| 2003-10-28T11:35:00+00:00 | 195.54 | 182.17 | 2.92 | 188.00 | 7.54 | 6 | No |
| 2003-10-28T11:36:00+00:00 | 192.85 | 182.29 | 3.13 | 188.55 | 4.30 | 7 | No |
| 2003-10-28T11:37:00+00:00 | 190.57 | 182.39 | 3.21 | 188.81 | 1.76 | 8 | No |
| 2003-10-28T11:38:00+00:00 | 190.41 | 182.58 | 3.45 | 189.48 | 0.93 | 9 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
