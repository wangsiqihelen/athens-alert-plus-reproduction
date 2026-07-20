# GLE71 · MCMU

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.62 | 7.72 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 MCMU station evidence](../../../assets/gle71/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:26:00+00:00 | 286.20 | 277.48 | 3.64 | 284.76 | 1.44 | 1 | No |
| 2012-05-16T23:30:00+00:00 | 286.52 | 277.61 | 3.55 | 284.72 | 1.80 | 1 | No |
| 2012-05-16T23:50:00+00:00 | 288.88 | 278.18 | 3.86 | 285.90 | 2.98 | 1 | No |
| 2012-05-17T00:29:00+00:00 | 287.95 | 278.67 | 3.88 | 286.44 | 1.51 | 1 | No |
| 2012-05-17T01:15:00+00:00 | 291.96 | 278.88 | 4.23 | 287.34 | 4.62 | 1 | No |
| 2012-05-17T01:34:00+00:00 | 288.86 | 279.33 | 4.29 | 287.90 | 0.96 | 1 | No |
| 2012-05-17T02:22:00+00:00 | 288.35 | 279.45 | 3.89 | 287.23 | 1.12 | 1 | No |
| 2012-05-17T02:33:00+00:00 | 292.46 | 280.22 | 4.35 | 288.92 | 3.54 | 1 | No |
| 2012-05-17T02:46:00+00:00 | 292.56 | 281.51 | 4.63 | 290.76 | 1.80 | 1 | No |
| 2012-05-17T03:08:00+00:00 | 294.17 | 283.82 | 4.66 | 293.14 | 1.03 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
