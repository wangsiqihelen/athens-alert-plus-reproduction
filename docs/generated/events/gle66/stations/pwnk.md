# GLE66 · PWNK

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2003-10-29T22:00:00+00:00 | 2003-10-29T22:00:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.89 | 5.89 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 PWNK station evidence](../../../assets/gle66/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T19:56:00+00:00 | 159.09 | 149.06 | 3.00 | 155.05 | 4.04 | 2 | No |
| 2003-10-29T21:59:00+00:00 | 165.11 | 153.45 | 2.88 | 159.22 | 5.89 | 2 | No |
| 2003-10-29T22:00:00+00:00 | 160.79 | 153.51 | 2.90 | 159.30 | 1.49 | 3 | Yes |
| 2003-10-29T22:01:00+00:00 | 163.65 | 153.67 | 2.91 | 159.49 | 4.16 | 4 | No |
| 2003-10-29T22:04:00+00:00 | 161.61 | 153.93 | 3.03 | 159.98 | 1.63 | 2 | No |
| 2003-10-29T22:05:00+00:00 | 163.51 | 154.15 | 3.34 | 160.83 | 2.68 | 3 | No |
| 2003-10-29T22:06:00+00:00 | 161.78 | 154.35 | 3.37 | 161.09 | 0.69 | 4 | No |
| 2003-10-29T22:10:00+00:00 | 163.04 | 155.10 | 3.62 | 162.35 | 0.69 | 2 | No |
| 2003-10-29T22:26:00+00:00 | 166.41 | 157.31 | 3.38 | 164.07 | 2.34 | 1 | No |
| 2003-10-29T22:37:00+00:00 | 168.46 | 158.79 | 3.71 | 166.21 | 2.25 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
