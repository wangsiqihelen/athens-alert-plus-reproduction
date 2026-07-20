# GLE66 · KIEL

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2003-10-29T21:07:00+00:00 | 2003-10-29T21:07:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 3.33 | 3.33 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 KIEL station evidence](../../../assets/gle66/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T19:04:00+00:00 | 129.80 | 122.74 | 2.47 | 128.92 | 0.88 | 1 | No |
| 2003-10-29T19:10:00+00:00 | 131.05 | 123.47 | 2.44 | 129.58 | 1.47 | 1 | No |
| 2003-10-29T21:05:00+00:00 | 133.38 | 124.78 | 2.11 | 130.05 | 3.33 | 1 | No |
| 2003-10-29T21:06:00+00:00 | 131.35 | 124.83 | 2.12 | 130.13 | 1.22 | 2 | No |
| 2003-10-29T21:07:00+00:00 | 132.48 | 124.80 | 2.10 | 130.05 | 2.43 | 3 | Yes |
| 2003-10-29T21:08:00+00:00 | 130.53 | 124.85 | 2.16 | 130.25 | 0.29 | 4 | No |
| 2003-10-29T21:31:00+00:00 | 135.38 | 125.82 | 2.68 | 132.52 | 2.86 | 1 | No |
| 2003-10-29T21:41:00+00:00 | 135.33 | 126.59 | 3.20 | 134.59 | 0.74 | 1 | No |
| 2003-10-29T23:55:00+00:00 | 137.27 | 130.76 | 2.27 | 136.44 | 0.83 | 1 | No |
| 2003-10-30T00:18:00+00:00 | 137.95 | 132.31 | 1.99 | 137.29 | 0.66 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
