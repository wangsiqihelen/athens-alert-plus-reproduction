# GLE71 · NANM

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 99.8% | 99.8% |
| Complete-baseline coverage | 85.5% | 85.5% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -1.56 | -0.02 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 NANM station evidence](../../../assets/gle71/stations/nanm.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-16T23:11:00+00:00 | 451.02 | 442.43 | 3.60 | 453.22 | -2.20 | 0 | No |
| 2012-05-16T23:19:00+00:00 | 450.96 | 442.37 | 3.79 | 453.75 | -2.79 | 0 | No |
| 2012-05-16T23:22:00+00:00 | 450.50 | 442.29 | 3.81 | 453.73 | -3.23 | 0 | No |
| 2012-05-17T01:36:00+00:00 | 451.88 | 444.25 | 3.54 | 454.88 | -3.00 | 0 | No |
| 2012-05-17T01:46:00+00:00 | 452.74 | 444.46 | 3.54 | 455.09 | -2.35 | 0 | No |
| 2012-05-17T02:33:00+00:00 | 453.55 | 443.00 | 4.59 | 456.76 | -3.21 | 0 | No |
| 2012-05-17T02:53:00+00:00 | 452.22 | 442.50 | 3.96 | 454.37 | -2.15 | 0 | No |
| 2012-05-17T02:54:00+00:00 | 451.92 | 442.56 | 4.02 | 454.61 | -2.69 | 0 | No |
| 2012-05-17T02:57:00+00:00 | 452.01 | 442.77 | 3.95 | 454.63 | -2.62 | 0 | No |
| 2012-05-17T06:00:00+00:00 | 456.11 | 445.19 | 4.16 | 457.67 | -1.56 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
