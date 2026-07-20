# GLE59 · MCMU

[← Back to the GLE59 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2000-07-14T10:41:00+00:00 | 2000-07-14T10:41:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 47.11 | 47.11 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2000-07-14T10:37:00+00:00`.

## Time-series evidence

![GLE59 MCMU station evidence](../../../assets/gle59/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2000-07-14T10:46:00+00:00 | 268.22 | 227.31 | 4.12 | 235.55 | 32.67 | 8 | No |
| 2000-07-14T10:47:00+00:00 | 278.47 | 227.68 | 4.75 | 237.18 | 41.29 | 9 | No |
| 2000-07-14T10:48:00+00:00 | 276.77 | 228.11 | 6.01 | 240.12 | 36.65 | 10 | No |
| 2000-07-14T10:49:00+00:00 | 287.02 | 228.69 | 7.24 | 243.18 | 43.84 | 11 | No |
| 2000-07-14T10:50:00+00:00 | 287.02 | 229.43 | 8.83 | 247.09 | 39.93 | 12 | No |
| 2000-07-14T10:51:00+00:00 | 297.27 | 230.09 | 10.04 | 250.16 | 47.11 | 13 | No |
| 2000-07-14T10:52:00+00:00 | 293.85 | 230.75 | 11.18 | 253.10 | 40.75 | 14 | No |
| 2000-07-14T10:53:00+00:00 | 288.72 | 231.69 | 12.70 | 257.09 | 31.63 | 15 | No |
| 2000-07-14T10:54:00+00:00 | 285.31 | 232.55 | 13.94 | 260.43 | 24.88 | 16 | No |
| 2000-07-14T10:55:00+00:00 | 283.60 | 233.51 | 15.60 | 264.72 | 18.88 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
