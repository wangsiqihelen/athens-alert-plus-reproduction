# GLE63 · OULU

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2001-12-26T05:59:00+00:00 | 2001-12-26T05:59:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 4.93 | 4.93 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 OULU station evidence](../../../assets/gle63/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T04:44:00+00:00 | 105.09 | 99.23 | 1.74 | 102.70 | 2.38 | 1 | No |
| 2001-12-26T05:42:00+00:00 | 103.25 | 98.82 | 1.97 | 102.76 | 0.49 | 2 | No |
| 2001-12-26T05:57:00+00:00 | 108.38 | 99.19 | 2.13 | 103.44 | 4.93 | 1 | No |
| 2001-12-26T05:58:00+00:00 | 108.09 | 99.25 | 2.16 | 103.57 | 4.52 | 2 | No |
| 2001-12-26T05:59:00+00:00 | 104.56 | 99.26 | 2.17 | 103.59 | 0.96 | 3 | Yes |
| 2001-12-26T06:01:00+00:00 | 106.93 | 99.29 | 2.20 | 103.69 | 3.25 | 1 | No |
| 2001-12-26T06:02:00+00:00 | 105.70 | 99.27 | 2.16 | 103.59 | 2.11 | 2 | No |
| 2001-12-26T06:03:00+00:00 | 107.25 | 99.47 | 2.44 | 104.34 | 2.91 | 3 | No |
| 2001-12-26T06:04:00+00:00 | 106.22 | 99.61 | 2.68 | 104.97 | 1.25 | 4 | No |
| 2001-12-26T06:15:00+00:00 | 109.06 | 100.87 | 3.37 | 107.61 | 1.46 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
