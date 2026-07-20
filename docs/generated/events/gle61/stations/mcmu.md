# GLE61 · MCMU

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-18T02:40:00+00:00 | 2001-04-18T02:40:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 17.89 | 17.89 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 MCMU station evidence](../../../assets/gle61/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T02:47:00+00:00 | 256.30 | 236.24 | 5.14 | 246.51 | 9.79 | 10 | No |
| 2001-04-18T02:48:00+00:00 | 258.44 | 236.50 | 5.42 | 247.34 | 11.10 | 11 | No |
| 2001-04-18T02:49:00+00:00 | 259.17 | 236.86 | 5.80 | 248.46 | 10.71 | 12 | No |
| 2001-04-18T02:50:00+00:00 | 258.52 | 237.14 | 5.93 | 249.00 | 9.52 | 13 | No |
| 2001-04-18T02:51:00+00:00 | 263.20 | 237.63 | 6.60 | 250.83 | 12.37 | 14 | No |
| 2001-04-18T02:52:00+00:00 | 256.82 | 238.02 | 6.96 | 251.93 | 4.89 | 15 | No |
| 2001-04-18T02:53:00+00:00 | 264.16 | 238.42 | 7.30 | 253.02 | 11.14 | 16 | No |
| 2001-04-18T02:54:00+00:00 | 260.94 | 238.82 | 7.72 | 254.27 | 6.67 | 17 | No |
| 2001-04-18T03:06:00+00:00 | 273.45 | 244.70 | 12.14 | 268.97 | 4.48 | 11 | No |
| 2001-04-18T03:07:00+00:00 | 270.44 | 245.20 | 12.40 | 270.00 | 0.44 | 12 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
