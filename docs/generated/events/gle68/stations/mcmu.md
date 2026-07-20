# GLE68 · MCMU

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 99.6% | 99.6% |
| Complete-baseline coverage | 82.3% | 82.3% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.31 | 3.31 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 MCMU station evidence](../../../assets/gle68/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T06:42:00+00:00 | 266.92 | 258.10 | 3.45 | 265.00 | 1.92 | 1 | No |
| 2005-01-17T07:03:00+00:00 | 266.14 | 258.02 | 3.43 | 264.89 | 1.25 | 1 | No |
| 2005-01-17T07:25:00+00:00 | 264.95 | 257.93 | 3.18 | 264.28 | 0.67 | 1 | No |
| 2005-01-17T08:30:00+00:00 | 266.15 | 258.25 | 3.54 | 265.32 | 0.83 | 1 | No |
| 2005-01-17T09:48:00+00:00 | 265.41 | 258.44 | 2.95 | 264.35 | 1.06 | 1 | No |
| 2005-01-17T09:57:00+00:00 | 265.55 | 258.62 | 2.95 | 264.53 | 1.02 | 1 | No |
| 2005-01-17T10:37:00+00:00 | 266.98 | 257.75 | 2.96 | 263.67 | 3.31 | 1 | No |
| 2005-01-17T10:55:00+00:00 | 266.39 | 258.25 | 3.07 | 264.38 | 2.01 | 1 | No |
| 2005-01-17T11:03:00+00:00 | 266.89 | 258.25 | 3.23 | 264.72 | 2.17 | 1 | No |
| 2005-01-17T11:11:00+00:00 | 266.53 | 258.77 | 3.34 | 265.45 | 1.08 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
