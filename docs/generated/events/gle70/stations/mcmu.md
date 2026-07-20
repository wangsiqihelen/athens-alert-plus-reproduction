# GLE70 · MCMU

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2006-12-13T03:06:00+00:00 | 2006-12-13T03:06:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 30.03 | 30.03 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 MCMU station evidence](../../../assets/gle70/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T03:14:00+00:00 | 303.36 | 269.91 | 5.48 | 280.88 | 22.48 | 11 | No |
| 2006-12-13T03:15:00+00:00 | 308.26 | 270.34 | 6.28 | 282.89 | 25.37 | 12 | No |
| 2006-12-13T03:16:00+00:00 | 303.70 | 270.77 | 6.95 | 284.68 | 19.02 | 13 | No |
| 2006-12-13T03:17:00+00:00 | 316.10 | 271.07 | 7.50 | 286.07 | 30.03 | 14 | No |
| 2006-12-13T03:18:00+00:00 | 313.28 | 271.50 | 8.24 | 287.97 | 25.31 | 15 | No |
| 2006-12-13T03:19:00+00:00 | 312.71 | 272.13 | 9.39 | 290.92 | 21.79 | 16 | No |
| 2006-12-13T03:20:00+00:00 | 318.14 | 272.80 | 10.15 | 293.10 | 25.04 | 17 | No |
| 2006-12-13T03:32:00+00:00 | 331.11 | 282.01 | 20.08 | 322.16 | 8.95 | 11 | No |
| 2006-12-13T03:33:00+00:00 | 325.75 | 282.97 | 20.71 | 324.40 | 1.35 | 12 | No |
| 2006-12-13T03:34:00+00:00 | 339.83 | 283.90 | 21.35 | 326.60 | 13.23 | 13 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
