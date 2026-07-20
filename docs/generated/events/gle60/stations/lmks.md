# GLE60 · LMKS

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T14:04:00+00:00 | 2001-04-15T14:04:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 26.58 | 26.58 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 LMKS station evidence](../../../assets/gle60/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:09:00+00:00 | 415.95 | 390.16 | 4.72 | 401.95 | 14.00 | 8 | No |
| 2001-04-15T14:10:00+00:00 | 422.93 | 390.49 | 5.06 | 403.14 | 19.79 | 9 | No |
| 2001-04-15T14:11:00+00:00 | 431.65 | 390.79 | 5.71 | 405.07 | 26.58 | 10 | No |
| 2001-04-15T14:12:00+00:00 | 432.05 | 391.21 | 6.44 | 407.30 | 24.75 | 11 | No |
| 2001-04-15T14:13:00+00:00 | 422.78 | 391.62 | 7.35 | 409.98 | 12.80 | 12 | No |
| 2001-04-15T14:14:00+00:00 | 426.27 | 392.13 | 7.92 | 411.94 | 14.33 | 13 | No |
| 2001-04-15T14:15:00+00:00 | 426.57 | 392.57 | 8.49 | 413.80 | 12.77 | 14 | No |
| 2001-04-15T14:16:00+00:00 | 435.10 | 393.10 | 9.35 | 416.47 | 18.63 | 15 | No |
| 2001-04-15T14:17:00+00:00 | 428.87 | 393.80 | 10.58 | 420.24 | 8.62 | 16 | No |
| 2001-04-15T14:18:00+00:00 | 440.07 | 394.40 | 11.67 | 423.58 | 16.48 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
