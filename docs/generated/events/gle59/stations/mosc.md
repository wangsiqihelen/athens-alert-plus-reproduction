# GLE59 · MOSC

[← Back to the GLE59 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 12 | 12 |
| First Station Alert | 2000-07-14T10:43:00+00:00 | 2000-07-14T10:43:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 12.97 | 12.97 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2000-07-14T10:37:00+00:00`.

## Time-series evidence

![GLE59 MOSC station evidence](../../../assets/gle59/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2000-07-14T10:43:00+00:00 | 203.20 | 190.77 | 3.05 | 198.39 | 4.81 | 3 | Yes |
| 2000-07-14T10:44:00+00:00 | 211.28 | 190.73 | 3.03 | 198.31 | 12.97 | 4 | No |
| 2000-07-14T10:45:00+00:00 | 204.37 | 190.81 | 3.19 | 198.78 | 5.59 | 5 | No |
| 2000-07-14T10:46:00+00:00 | 209.35 | 191.00 | 3.23 | 199.08 | 10.27 | 6 | No |
| 2000-07-14T10:47:00+00:00 | 206.43 | 191.19 | 3.38 | 199.64 | 6.79 | 7 | No |
| 2000-07-14T10:48:00+00:00 | 205.12 | 191.39 | 3.83 | 200.95 | 4.17 | 8 | No |
| 2000-07-14T10:49:00+00:00 | 205.63 | 191.56 | 4.12 | 201.85 | 3.78 | 9 | No |
| 2000-07-14T10:50:00+00:00 | 208.98 | 191.92 | 4.83 | 204.00 | 4.98 | 10 | No |
| 2000-07-14T10:51:00+00:00 | 208.63 | 192.22 | 5.04 | 204.82 | 3.81 | 11 | No |
| 2000-07-14T10:52:00+00:00 | 213.93 | 192.52 | 5.50 | 206.28 | 7.65 | 12 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
