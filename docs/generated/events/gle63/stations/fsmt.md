# GLE63 · FSMT

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.20 | 3.20 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 FSMT station evidence](../../../assets/gle63/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T05:44:00+00:00 | 202.84 | 195.83 | 2.55 | 200.93 | 1.91 | 1 | No |
| 2001-12-26T06:06:00+00:00 | 200.89 | 195.98 | 2.34 | 200.65 | 0.24 | 1 | No |
| 2001-12-26T06:08:00+00:00 | 203.92 | 196.05 | 2.33 | 200.72 | 3.20 | 1 | No |
| 2001-12-26T06:11:00+00:00 | 201.19 | 196.03 | 2.38 | 200.80 | 0.39 | 1 | No |
| 2001-12-26T06:28:00+00:00 | 203.44 | 196.69 | 2.71 | 202.11 | 1.33 | 1 | No |
| 2001-12-26T06:30:00+00:00 | 202.39 | 196.78 | 2.72 | 202.23 | 0.16 | 1 | No |
| 2001-12-26T06:44:00+00:00 | 204.75 | 197.54 | 3.00 | 203.54 | 1.21 | 1 | No |
| 2001-12-26T06:45:00+00:00 | 204.12 | 197.58 | 3.01 | 203.59 | 0.53 | 2 | No |
| 2001-12-26T06:49:00+00:00 | 204.25 | 197.64 | 2.97 | 203.57 | 0.68 | 1 | No |
| 2001-12-26T09:10:00+00:00 | 203.49 | 196.35 | 2.39 | 201.13 | 2.36 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
