# GLE66 · NEWK

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 97.1% | 97.1% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2003-10-29T21:07:00+00:00 | 2003-10-29T21:07:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.10 | 5.10 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 NEWK station evidence](../../../assets/gle66/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T21:06:00+00:00 | 78.99 | 70.77 | 1.59 | 73.95 | 5.04 | 2 | No |
| 2003-10-29T21:07:00+00:00 | 76.30 | 70.88 | 1.67 | 74.21 | 2.09 | 3 | Yes |
| 2003-10-29T21:08:00+00:00 | 77.66 | 70.86 | 1.66 | 74.18 | 3.48 | 4 | No |
| 2003-10-29T21:09:00+00:00 | 76.18 | 70.89 | 1.67 | 74.24 | 1.94 | 5 | No |
| 2003-10-29T21:15:00+00:00 | 77.48 | 71.50 | 2.42 | 76.33 | 1.15 | 3 | No |
| 2003-10-29T21:18:00+00:00 | 81.66 | 71.65 | 2.45 | 76.56 | 5.10 | 2 | No |
| 2003-10-29T21:19:00+00:00 | 81.26 | 71.76 | 2.52 | 76.79 | 4.47 | 3 | No |
| 2003-10-29T21:20:00+00:00 | 80.24 | 71.86 | 2.57 | 76.99 | 3.25 | 4 | No |
| 2003-10-29T21:21:00+00:00 | 80.78 | 71.99 | 2.65 | 77.29 | 3.49 | 5 | No |
| 2003-10-29T21:24:00+00:00 | 81.31 | 72.38 | 3.06 | 78.50 | 2.81 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
