# GLE65 · PWNK

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 98.3% | 98.3% |
| Complete-baseline coverage | 84.1% | 84.1% |
| Maximum consecutive exceedances | 15 | 15 |
| First Station Alert | 2003-10-28T11:40:00+00:00 | 2003-10-28T11:40:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 6.80 | 6.80 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 PWNK station evidence](../../../assets/gle65/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:43:00+00:00 | 191.33 | 183.70 | 2.68 | 189.06 | 2.27 | 6 | No |
| 2003-10-28T11:44:00+00:00 | 193.99 | 183.92 | 2.93 | 189.77 | 4.22 | 7 | No |
| 2003-10-28T11:45:00+00:00 | 196.82 | 183.99 | 3.01 | 190.02 | 6.80 | 8 | No |
| 2003-10-28T11:46:00+00:00 | 192.71 | 184.08 | 3.14 | 190.36 | 2.35 | 9 | No |
| 2003-10-28T11:47:00+00:00 | 193.00 | 184.23 | 3.19 | 190.61 | 2.39 | 10 | No |
| 2003-10-28T11:48:00+00:00 | 191.72 | 184.30 | 3.26 | 190.82 | 0.90 | 11 | No |
| 2003-10-28T11:49:00+00:00 | 193.72 | 184.51 | 3.30 | 191.12 | 2.60 | 12 | No |
| 2003-10-28T11:50:00+00:00 | 192.98 | 184.62 | 3.51 | 191.63 | 1.35 | 13 | No |
| 2003-10-28T11:51:00+00:00 | 194.29 | 184.77 | 3.82 | 192.42 | 1.87 | 14 | No |
| 2003-10-28T11:52:00+00:00 | 198.89 | 184.91 | 3.96 | 192.83 | 6.06 | 15 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
