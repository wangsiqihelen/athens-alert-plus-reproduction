# GLE70 · MOSC

[← Back to the GLE70 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 16 | 16 |
| First Station Alert | 2006-12-13T02:53:00+00:00 | 2006-12-13T02:53:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 39.95 | 39.95 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2006-12-13T02:53:00+00:00`.

## Time-series evidence

![GLE70 MOSC station evidence](../../../assets/gle70/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2006-12-13T02:57:00+00:00 | 271.56 | 224.81 | 3.47 | 233.48 | 38.08 | 7 | No |
| 2006-12-13T02:58:00+00:00 | 275.65 | 225.23 | 4.19 | 235.70 | 39.95 | 8 | No |
| 2006-12-13T02:59:00+00:00 | 275.12 | 225.65 | 4.92 | 237.94 | 37.18 | 9 | No |
| 2006-12-13T03:00:00+00:00 | 280.15 | 226.11 | 5.80 | 240.61 | 39.54 | 10 | No |
| 2006-12-13T03:01:00+00:00 | 280.97 | 226.61 | 7.07 | 244.29 | 36.68 | 11 | No |
| 2006-12-13T03:02:00+00:00 | 272.56 | 227.39 | 8.54 | 248.74 | 23.82 | 12 | No |
| 2006-12-13T03:03:00+00:00 | 275.23 | 228.17 | 10.26 | 253.82 | 21.41 | 13 | No |
| 2006-12-13T03:04:00+00:00 | 276.76 | 229.02 | 11.94 | 258.87 | 17.89 | 14 | No |
| 2006-12-13T03:05:00+00:00 | 268.14 | 229.89 | 13.31 | 263.17 | 4.97 | 15 | No |
| 2006-12-13T03:06:00+00:00 | 270.39 | 230.70 | 14.81 | 267.72 | 2.67 | 16 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
