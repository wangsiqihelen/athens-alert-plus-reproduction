# GLE65 · MCMU

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2003-10-28T11:22:00+00:00 | 2003-10-28T11:22:00+00:00 |
| Station Alert starts | 3 | 3 |
| Maximum excess above threshold | 43.05 | 43.05 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 MCMU station evidence](../../../assets/gle65/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T11:32:00+00:00 | 261.90 | 229.84 | 5.83 | 241.50 | 20.40 | 13 | No |
| 2003-10-28T11:33:00+00:00 | 266.94 | 230.31 | 6.48 | 243.28 | 23.66 | 14 | No |
| 2003-10-28T11:34:00+00:00 | 270.04 | 230.75 | 7.05 | 244.85 | 25.19 | 15 | No |
| 2003-10-28T11:35:00+00:00 | 276.61 | 231.28 | 7.91 | 247.10 | 29.51 | 16 | No |
| 2003-10-28T11:36:00+00:00 | 273.88 | 231.90 | 8.90 | 249.69 | 24.19 | 17 | No |
| 2003-10-28T11:50:00+00:00 | 315.61 | 243.74 | 21.05 | 285.84 | 29.77 | 13 | No |
| 2003-10-28T11:51:00+00:00 | 331.27 | 244.83 | 21.69 | 288.22 | 43.05 | 14 | No |
| 2003-10-28T11:52:00+00:00 | 332.51 | 245.96 | 22.54 | 291.04 | 41.47 | 15 | No |
| 2003-10-28T11:53:00+00:00 | 329.27 | 247.22 | 23.76 | 294.74 | 34.53 | 16 | No |
| 2003-10-28T11:54:00+00:00 | 328.16 | 248.61 | 24.88 | 298.37 | 29.79 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
