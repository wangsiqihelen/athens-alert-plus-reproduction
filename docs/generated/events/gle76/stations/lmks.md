# GLE76 · LMKS

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -1.56 | -1.56 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 LMKS station evidence](../../../assets/gle76/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:09:00+00:00 | 413.52 | 408.07 | 3.54 | 416.91 | -3.39 | 0 | No |
| 2024-11-21T18:12:00+00:00 | 413.86 | 408.05 | 3.40 | 416.55 | -2.69 | 0 | No |
| 2024-11-21T18:25:00+00:00 | 413.73 | 408.42 | 2.86 | 415.58 | -1.85 | 0 | No |
| 2024-11-21T18:41:00+00:00 | 413.19 | 408.30 | 3.01 | 415.81 | -2.61 | 0 | No |
| 2024-11-21T18:43:00+00:00 | 414.03 | 408.40 | 2.96 | 415.80 | -1.77 | 0 | No |
| 2024-11-21T18:55:00+00:00 | 413.53 | 408.32 | 2.94 | 415.67 | -2.14 | 0 | No |
| 2024-11-21T18:59:00+00:00 | 411.99 | 408.32 | 2.92 | 415.63 | -3.64 | 0 | No |
| 2024-11-21T19:11:00+00:00 | 412.50 | 408.43 | 3.04 | 416.04 | -3.55 | 0 | No |
| 2024-11-21T19:12:00+00:00 | 412.90 | 408.39 | 3.06 | 416.04 | -3.14 | 0 | No |
| 2024-11-21T19:24:00+00:00 | 414.42 | 407.80 | 3.27 | 415.99 | -1.56 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
