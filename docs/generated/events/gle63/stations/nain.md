# GLE63 · NAIN

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 7 | 7 |
| First Station Alert | 2001-12-26T06:06:00+00:00 | 2001-12-26T06:06:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6.68 | 6.68 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 NAIN station evidence](../../../assets/gle63/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T03:36:00+00:00 | 203.22 | 194.75 | 2.41 | 200.77 | 2.45 | 1 | No |
| 2001-12-26T06:01:00+00:00 | 201.87 | 194.61 | 2.47 | 200.79 | 1.08 | 2 | No |
| 2001-12-26T06:04:00+00:00 | 206.89 | 194.76 | 2.50 | 201.00 | 5.89 | 1 | No |
| 2001-12-26T06:05:00+00:00 | 205.59 | 194.84 | 2.53 | 201.16 | 4.43 | 2 | No |
| 2001-12-26T06:06:00+00:00 | 204.97 | 194.94 | 2.67 | 201.61 | 3.36 | 3 | Yes |
| 2001-12-26T06:07:00+00:00 | 208.72 | 195.03 | 2.81 | 202.04 | 6.68 | 4 | No |
| 2001-12-26T06:08:00+00:00 | 204.81 | 195.14 | 2.87 | 202.31 | 2.50 | 5 | No |
| 2001-12-26T06:09:00+00:00 | 203.54 | 195.21 | 2.88 | 202.41 | 1.13 | 6 | No |
| 2001-12-26T06:10:00+00:00 | 207.54 | 195.41 | 3.25 | 203.53 | 4.01 | 7 | No |
| 2001-12-26T06:13:00+00:00 | 206.79 | 195.93 | 4.01 | 205.96 | 0.83 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
