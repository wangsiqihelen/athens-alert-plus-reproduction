# GLE66 · OULU

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2003-10-29T21:54:00+00:00 | 2003-10-29T21:54:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 3.29 | 3.29 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 OULU station evidence](../../../assets/gle66/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:00:00+00:00 | 78.47 | 73.03 | 1.63 | 76.29 | 2.18 | 2 | No |
| 2003-10-29T18:45:00+00:00 | 80.20 | 74.10 | 1.77 | 77.64 | 2.56 | 1 | No |
| 2003-10-29T18:58:00+00:00 | 79.15 | 74.85 | 1.88 | 78.60 | 0.56 | 2 | No |
| 2003-10-29T19:00:00+00:00 | 81.53 | 74.97 | 1.87 | 78.72 | 2.81 | 1 | No |
| 2003-10-29T19:18:00+00:00 | 80.41 | 75.75 | 2.11 | 79.97 | 0.44 | 2 | No |
| 2003-10-29T21:53:00+00:00 | 80.95 | 76.92 | 1.85 | 80.61 | 0.33 | 2 | No |
| 2003-10-29T21:54:00+00:00 | 81.72 | 76.95 | 1.87 | 80.69 | 1.03 | 3 | Yes |
| 2003-10-29T22:25:00+00:00 | 85.17 | 78.26 | 2.26 | 82.78 | 2.39 | 1 | No |
| 2003-10-29T23:00:00+00:00 | 86.78 | 79.85 | 2.28 | 84.41 | 2.37 | 1 | No |
| 2003-10-30T00:45:00+00:00 | 89.10 | 81.48 | 2.17 | 85.81 | 3.29 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
