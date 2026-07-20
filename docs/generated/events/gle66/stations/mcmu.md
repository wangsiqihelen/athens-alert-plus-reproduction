# GLE66 · MCMU

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 14 | 14 |
| First Station Alert | 2003-10-29T18:11:00+00:00 | 2003-10-29T18:11:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 26.81 | 26.81 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 MCMU station evidence](../../../assets/gle66/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T21:05:00+00:00 | 227.79 | 200.20 | 3.42 | 207.03 | 20.76 | 5 | No |
| 2003-10-29T21:06:00+00:00 | 229.47 | 200.31 | 3.41 | 207.12 | 22.35 | 6 | No |
| 2003-10-29T21:07:00+00:00 | 232.92 | 200.54 | 3.86 | 208.25 | 24.67 | 7 | No |
| 2003-10-29T21:08:00+00:00 | 235.98 | 200.73 | 4.22 | 209.17 | 26.81 | 8 | No |
| 2003-10-29T21:09:00+00:00 | 236.01 | 200.96 | 4.63 | 210.23 | 25.78 | 9 | No |
| 2003-10-29T21:10:00+00:00 | 226.64 | 201.39 | 5.47 | 212.34 | 14.30 | 10 | No |
| 2003-10-29T21:11:00+00:00 | 220.52 | 201.84 | 6.45 | 214.73 | 5.79 | 11 | No |
| 2003-10-29T21:12:00+00:00 | 220.29 | 202.29 | 7.37 | 217.02 | 3.27 | 12 | No |
| 2003-10-29T21:13:00+00:00 | 229.76 | 202.89 | 8.32 | 219.54 | 10.22 | 13 | No |
| 2003-10-29T21:14:00+00:00 | 226.42 | 203.45 | 9.36 | 222.16 | 4.26 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
