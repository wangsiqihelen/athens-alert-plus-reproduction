# GLE66 · ESOI

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.68 | 1.68 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 ESOI station evidence](../../../assets/gle66/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:07:00+00:00 | 141.60 | 136.29 | 1.98 | 141.26 | 0.34 | 1 | No |
| 2003-10-29T18:21:00+00:00 | 143.28 | 136.87 | 2.19 | 142.33 | 0.95 | 1 | No |
| 2003-10-29T18:23:00+00:00 | 143.46 | 136.92 | 2.23 | 142.49 | 0.97 | 1 | No |
| 2003-10-29T18:38:00+00:00 | 146.10 | 137.85 | 2.69 | 144.58 | 1.52 | 1 | No |
| 2003-10-29T18:43:00+00:00 | 145.61 | 138.26 | 2.78 | 145.20 | 0.41 | 1 | No |
| 2003-10-29T19:00:00+00:00 | 148.75 | 140.06 | 2.80 | 147.07 | 1.68 | 2 | No |
| 2003-10-29T20:14:00+00:00 | 148.43 | 143.44 | 1.87 | 148.12 | 0.31 | 1 | No |
| 2003-10-29T20:53:00+00:00 | 148.76 | 143.84 | 1.82 | 148.39 | 0.37 | 2 | No |
| 2003-10-29T23:41:00+00:00 | 151.52 | 144.45 | 2.36 | 150.35 | 1.17 | 1 | No |
| 2003-10-29T23:59:00+00:00 | 151.97 | 145.39 | 2.41 | 151.41 | 0.56 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
