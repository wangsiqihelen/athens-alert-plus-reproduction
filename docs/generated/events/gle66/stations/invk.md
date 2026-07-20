# GLE66 · INVK

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2003-10-29T21:30:00+00:00 | 2003-10-29T21:30:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 3.31 | 3.31 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 INVK station evidence](../../../assets/gle66/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T20:08:00+00:00 | 142.50 | 134.44 | 2.37 | 139.19 | 3.31 | 1 | No |
| 2003-10-29T20:09:00+00:00 | 140.37 | 134.47 | 2.38 | 139.22 | 1.15 | 2 | No |
| 2003-10-29T21:29:00+00:00 | 144.87 | 138.66 | 2.55 | 143.76 | 1.11 | 2 | No |
| 2003-10-29T21:30:00+00:00 | 145.56 | 138.63 | 2.56 | 143.76 | 1.80 | 3 | Yes |
| 2003-10-29T21:31:00+00:00 | 144.34 | 138.59 | 2.59 | 143.78 | 0.56 | 4 | No |
| 2003-10-29T21:37:00+00:00 | 147.30 | 139.07 | 3.01 | 145.10 | 2.20 | 1 | No |
| 2003-10-29T21:59:00+00:00 | 149.88 | 140.80 | 3.67 | 148.14 | 1.74 | 2 | No |
| 2003-10-29T22:04:00+00:00 | 151.52 | 141.30 | 3.75 | 148.80 | 2.72 | 1 | No |
| 2003-10-29T22:06:00+00:00 | 152.28 | 141.65 | 3.81 | 149.27 | 3.01 | 1 | No |
| 2003-10-29T22:09:00+00:00 | 151.35 | 141.99 | 3.72 | 149.43 | 1.92 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
