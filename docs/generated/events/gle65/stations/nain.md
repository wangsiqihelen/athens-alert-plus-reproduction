# GLE65 · NAIN

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2003-10-28T12:01:00+00:00 | 2003-10-28T12:01:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.58 | 5.58 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 NAIN station evidence](../../../assets/gle65/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:37:00+00:00 | 190.56 | 182.64 | 2.46 | 188.81 | 1.75 | 1 | No |
| 2003-10-28T11:41:00+00:00 | 191.85 | 182.87 | 2.67 | 189.54 | 2.31 | 1 | No |
| 2003-10-28T11:42:00+00:00 | 190.16 | 182.92 | 2.68 | 189.61 | 0.55 | 2 | No |
| 2003-10-28T11:44:00+00:00 | 194.08 | 183.16 | 2.92 | 190.46 | 3.62 | 1 | No |
| 2003-10-28T11:49:00+00:00 | 193.80 | 183.77 | 3.36 | 192.17 | 1.63 | 1 | No |
| 2003-10-28T11:57:00+00:00 | 196.05 | 184.87 | 4.09 | 195.10 | 0.95 | 2 | No |
| 2003-10-28T11:59:00+00:00 | 201.01 | 185.22 | 4.09 | 195.43 | 5.58 | 1 | No |
| 2003-10-28T12:00:00+00:00 | 200.05 | 185.38 | 4.18 | 195.83 | 4.22 | 2 | No |
| 2003-10-28T12:01:00+00:00 | 196.79 | 185.57 | 4.28 | 196.27 | 0.52 | 3 | Yes |
| 2003-10-28T12:02:00+00:00 | 200.81 | 185.79 | 4.44 | 196.90 | 3.91 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
