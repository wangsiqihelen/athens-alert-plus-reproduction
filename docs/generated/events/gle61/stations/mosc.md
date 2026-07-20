# GLE61 · MOSC

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2001-04-18T02:45:00+00:00 | 2001-04-18T02:45:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.90 | 5.90 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 MOSC station evidence](../../../assets/gle61/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T02:43:00+00:00 | 212.83 | 203.95 | 2.99 | 211.43 | 1.40 | 1 | No |
| 2001-04-18T02:44:00+00:00 | 212.25 | 204.10 | 3.04 | 211.70 | 0.55 | 2 | No |
| 2001-04-18T02:45:00+00:00 | 211.97 | 204.23 | 2.99 | 211.71 | 0.26 | 3 | Yes |
| 2001-04-18T02:46:00+00:00 | 213.65 | 204.39 | 3.01 | 211.92 | 1.73 | 4 | No |
| 2001-04-18T02:48:00+00:00 | 215.12 | 204.63 | 3.25 | 212.75 | 2.37 | 1 | No |
| 2001-04-18T02:51:00+00:00 | 219.80 | 205.11 | 3.51 | 213.90 | 5.90 | 2 | No |
| 2001-04-18T02:52:00+00:00 | 216.82 | 205.25 | 3.68 | 214.46 | 2.36 | 3 | No |
| 2001-04-18T02:53:00+00:00 | 217.70 | 205.39 | 3.72 | 214.68 | 3.02 | 4 | No |
| 2001-04-18T02:55:00+00:00 | 219.08 | 205.71 | 4.01 | 215.75 | 3.33 | 1 | No |
| 2001-04-18T02:56:00+00:00 | 219.20 | 205.91 | 4.11 | 216.18 | 3.02 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
