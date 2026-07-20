# GLE63 · APTY

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 8 | 8 |
| First Station Alert | 2001-12-26T05:52:00+00:00 | 2001-12-26T05:52:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 4.25 | 4.25 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 APTY station evidence](../../../assets/gle63/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T05:50:00+00:00 | 171.00 | 163.00 | 2.12 | 168.30 | 2.70 | 1 | No |
| 2001-12-26T05:51:00+00:00 | 169.00 | 163.09 | 2.11 | 168.38 | 0.62 | 2 | No |
| 2001-12-26T05:52:00+00:00 | 169.40 | 163.20 | 2.12 | 168.49 | 0.91 | 3 | Yes |
| 2001-12-26T05:56:00+00:00 | 170.70 | 163.51 | 2.24 | 169.11 | 1.59 | 2 | No |
| 2001-12-26T05:57:00+00:00 | 172.50 | 163.57 | 2.34 | 169.42 | 3.08 | 3 | No |
| 2001-12-26T05:58:00+00:00 | 173.40 | 163.74 | 2.39 | 169.70 | 3.70 | 4 | No |
| 2001-12-26T05:59:00+00:00 | 174.20 | 163.81 | 2.46 | 169.95 | 4.25 | 5 | No |
| 2001-12-26T06:00:00+00:00 | 170.90 | 163.85 | 2.47 | 170.03 | 0.87 | 6 | No |
| 2001-12-26T06:01:00+00:00 | 173.20 | 163.99 | 2.50 | 170.23 | 2.97 | 7 | No |
| 2001-12-26T06:02:00+00:00 | 174.60 | 164.14 | 2.62 | 170.70 | 3.90 | 8 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
