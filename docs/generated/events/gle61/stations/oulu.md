# GLE61 · OULU

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 9 | 9 |
| First Station Alert | 2001-04-18T02:43:00+00:00 | 2001-04-18T02:43:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 8.14 | 8.14 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 OULU station evidence](../../../assets/gle61/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T02:44:00+00:00 | 102.89 | 96.01 | 2.15 | 100.30 | 2.59 | 4 | No |
| 2001-04-18T02:45:00+00:00 | 102.31 | 96.05 | 2.19 | 100.43 | 1.88 | 5 | No |
| 2001-04-18T02:46:00+00:00 | 104.55 | 96.15 | 2.13 | 100.41 | 4.14 | 6 | No |
| 2001-04-18T02:47:00+00:00 | 101.89 | 96.27 | 2.29 | 100.85 | 1.03 | 7 | No |
| 2001-04-18T02:48:00+00:00 | 104.17 | 96.40 | 2.49 | 101.38 | 2.78 | 8 | No |
| 2001-04-18T02:49:00+00:00 | 107.78 | 96.46 | 2.58 | 101.62 | 6.16 | 9 | No |
| 2001-04-18T02:55:00+00:00 | 108.95 | 97.13 | 3.43 | 103.99 | 4.96 | 5 | No |
| 2001-04-18T02:56:00+00:00 | 106.46 | 97.17 | 3.45 | 104.06 | 2.40 | 6 | No |
| 2001-04-18T02:57:00+00:00 | 105.92 | 97.34 | 3.53 | 104.40 | 1.52 | 7 | No |
| 2001-04-18T03:02:00+00:00 | 109.79 | 98.26 | 4.31 | 106.88 | 2.91 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
