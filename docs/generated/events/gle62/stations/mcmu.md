# GLE62 · MCMU

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 7 | 7 |
| First Station Alert | 2001-11-04T16:57:00+00:00 | 2001-11-04T16:57:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 9.79 | 9.79 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 MCMU station evidence](../../../assets/gle62/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T16:48:00+00:00 | 267.46 | 250.68 | 3.50 | 257.67 | 9.79 | 1 | No |
| 2001-11-04T16:51:00+00:00 | 262.14 | 250.88 | 3.66 | 258.20 | 3.94 | 2 | No |
| 2001-11-04T16:53:00+00:00 | 263.86 | 251.07 | 3.66 | 258.39 | 5.47 | 1 | No |
| 2001-11-04T16:55:00+00:00 | 266.04 | 251.38 | 4.27 | 259.91 | 6.13 | 1 | No |
| 2001-11-04T16:56:00+00:00 | 263.50 | 251.49 | 4.35 | 260.19 | 3.31 | 2 | No |
| 2001-11-04T16:57:00+00:00 | 261.52 | 251.72 | 4.54 | 260.80 | 0.72 | 3 | Yes |
| 2001-11-04T16:58:00+00:00 | 262.10 | 251.77 | 4.57 | 260.90 | 1.20 | 4 | No |
| 2001-11-04T16:59:00+00:00 | 263.95 | 252.00 | 4.82 | 261.64 | 2.31 | 5 | No |
| 2001-11-04T17:00:00+00:00 | 266.71 | 252.02 | 4.83 | 261.69 | 5.02 | 6 | No |
| 2001-11-04T17:01:00+00:00 | 270.42 | 252.23 | 5.16 | 262.55 | 7.87 | 7 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
