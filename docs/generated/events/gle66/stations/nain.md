# GLE66 · NAIN

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2003-10-29T22:43:00+00:00 | 2003-10-29T22:43:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.74 | 2.74 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 NAIN station evidence](../../../assets/gle66/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:20:00+00:00 | 153.86 | 146.55 | 2.51 | 152.82 | 1.04 | 1 | No |
| 2003-10-29T20:11:00+00:00 | 154.11 | 147.84 | 2.30 | 153.60 | 0.51 | 1 | No |
| 2003-10-29T20:40:00+00:00 | 157.46 | 149.27 | 2.78 | 156.21 | 1.25 | 1 | No |
| 2003-10-29T22:03:00+00:00 | 160.02 | 152.01 | 2.97 | 159.44 | 0.58 | 1 | No |
| 2003-10-29T22:05:00+00:00 | 162.05 | 152.33 | 3.02 | 159.89 | 2.16 | 1 | No |
| 2003-10-29T22:41:00+00:00 | 164.41 | 155.84 | 3.22 | 163.89 | 0.52 | 1 | No |
| 2003-10-29T22:42:00+00:00 | 164.02 | 155.80 | 3.22 | 163.84 | 0.18 | 2 | No |
| 2003-10-29T22:43:00+00:00 | 165.28 | 155.94 | 3.22 | 164.00 | 1.28 | 3 | Yes |
| 2003-10-29T22:45:00+00:00 | 166.98 | 156.25 | 3.20 | 164.24 | 2.74 | 1 | No |
| 2003-10-29T23:46:00+00:00 | 171.28 | 161.52 | 2.98 | 168.98 | 2.30 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
