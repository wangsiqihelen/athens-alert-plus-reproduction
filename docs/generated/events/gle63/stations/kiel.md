# GLE63 · KIEL

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.31 | 2.31 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 KIEL station evidence](../../../assets/gle63/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T04:44:00+00:00 | 166.67 | 159.57 | 2.41 | 165.58 | 1.09 | 1 | No |
| 2001-12-26T04:50:00+00:00 | 168.28 | 159.93 | 2.53 | 166.26 | 2.02 | 1 | No |
| 2001-12-26T05:56:00+00:00 | 168.25 | 159.74 | 2.68 | 166.44 | 1.81 | 1 | No |
| 2001-12-26T06:16:00+00:00 | 167.80 | 160.38 | 2.79 | 167.34 | 0.46 | 1 | No |
| 2001-12-26T07:29:00+00:00 | 170.03 | 160.98 | 2.70 | 167.72 | 2.31 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
