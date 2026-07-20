# GLE65 · LMKS

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 14 | 14 |
| First Station Alert | 2003-10-28T11:15:00+00:00 | 2003-10-28T11:15:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 28.58 | 28.58 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 LMKS station evidence](../../../assets/gle65/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:17:00+00:00 | 416.57 | 385.21 | 3.02 | 392.75 | 23.81 | 5 | No |
| 2003-10-28T11:18:00+00:00 | 421.35 | 385.19 | 3.03 | 392.77 | 28.58 | 6 | No |
| 2003-10-28T11:19:00+00:00 | 415.62 | 385.44 | 3.21 | 393.47 | 22.15 | 7 | No |
| 2003-10-28T11:20:00+00:00 | 412.85 | 385.63 | 3.75 | 395.02 | 17.83 | 8 | No |
| 2003-10-28T11:21:00+00:00 | 412.20 | 385.92 | 4.21 | 396.45 | 15.75 | 9 | No |
| 2003-10-28T11:22:00+00:00 | 410.22 | 386.38 | 5.67 | 400.56 | 9.66 | 10 | No |
| 2003-10-28T11:23:00+00:00 | 420.48 | 386.91 | 6.87 | 404.10 | 16.39 | 11 | No |
| 2003-10-28T11:24:00+00:00 | 415.38 | 387.47 | 8.19 | 407.93 | 7.45 | 12 | No |
| 2003-10-28T11:25:00+00:00 | 414.55 | 387.89 | 8.95 | 410.28 | 4.27 | 13 | No |
| 2003-10-28T11:26:00+00:00 | 419.38 | 388.34 | 9.51 | 412.12 | 7.27 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
