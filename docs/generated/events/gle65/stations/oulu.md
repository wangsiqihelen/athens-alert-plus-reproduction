# GLE65 · OULU

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 9 | 9 |
| First Station Alert | 2003-10-28T11:47:00+00:00 | 2003-10-28T11:47:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.73 | 5.73 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 OULU station evidence](../../../assets/gle65/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T08:12:00+00:00 | 99.82 | 93.19 | 1.87 | 96.93 | 2.89 | 1 | No |
| 2003-10-28T11:42:00+00:00 | 97.57 | 93.00 | 2.02 | 97.05 | 0.52 | 2 | No |
| 2003-10-28T11:46:00+00:00 | 98.72 | 93.16 | 1.97 | 97.11 | 1.61 | 2 | No |
| 2003-10-28T11:47:00+00:00 | 102.03 | 93.21 | 2.04 | 97.29 | 4.74 | 3 | Yes |
| 2003-10-28T11:48:00+00:00 | 99.00 | 93.29 | 2.12 | 97.52 | 1.48 | 4 | No |
| 2003-10-28T11:49:00+00:00 | 100.15 | 93.23 | 2.09 | 97.42 | 2.73 | 5 | No |
| 2003-10-28T11:50:00+00:00 | 98.36 | 93.30 | 2.12 | 97.55 | 0.81 | 6 | No |
| 2003-10-28T11:51:00+00:00 | 103.52 | 93.42 | 2.19 | 97.79 | 5.73 | 7 | No |
| 2003-10-28T11:52:00+00:00 | 99.41 | 93.53 | 2.28 | 98.10 | 1.31 | 8 | No |
| 2003-10-28T11:53:00+00:00 | 101.59 | 93.72 | 2.51 | 98.73 | 2.85 | 9 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
