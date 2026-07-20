# GLE66 · KERG

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.5% | 99.5% |
| Complete-baseline coverage | 85.0% | 85.0% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2003-10-29T21:36:00+00:00 | 2003-10-29T21:36:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 12.33 | 12.33 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 KERG station evidence](../../../assets/gle66/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:03:00+00:00 | 158.97 | 150.39 | 2.79 | 157.37 | 1.61 | 1 | No |
| 2003-10-29T18:18:00+00:00 | 160.52 | 152.21 | 3.21 | 160.25 | 0.28 | 2 | No |
| 2003-10-29T19:07:00+00:00 | 166.26 | 157.47 | 2.56 | 163.87 | 2.39 | 1 | No |
| 2003-10-29T20:17:00+00:00 | 167.09 | 159.84 | 2.11 | 165.11 | 1.98 | 1 | No |
| 2003-10-29T20:28:00+00:00 | 167.71 | 159.88 | 2.40 | 165.88 | 1.83 | 1 | No |
| 2003-10-29T21:34:00+00:00 | 174.90 | 160.06 | 2.77 | 166.98 | 7.92 | 1 | No |
| 2003-10-29T21:35:00+00:00 | 174.28 | 160.18 | 2.85 | 167.31 | 6.97 | 2 | No |
| 2003-10-29T21:36:00+00:00 | 179.80 | 160.25 | 2.89 | 167.48 | 12.33 | 3 | Yes |
| 2003-10-29T21:37:00+00:00 | 175.51 | 160.29 | 2.94 | 167.64 | 7.87 | 4 | No |
| 2003-10-29T21:38:00+00:00 | 169.99 | 160.45 | 3.13 | 168.28 | 1.71 | 5 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
