# GLE61 · KIEL

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2001-04-18T02:44:00+00:00 | 2001-04-18T02:44:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.83 | 2.83 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 KIEL station evidence](../../../assets/gle61/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T00:21:00+00:00 | 161.12 | 153.94 | 2.52 | 160.24 | 0.88 | 1 | No |
| 2001-04-18T01:28:00+00:00 | 161.75 | 154.50 | 2.49 | 160.71 | 1.04 | 1 | No |
| 2001-04-18T02:40:00+00:00 | 160.22 | 151.93 | 2.81 | 158.96 | 1.26 | 2 | No |
| 2001-04-18T02:42:00+00:00 | 160.27 | 152.15 | 2.78 | 159.09 | 1.18 | 1 | No |
| 2001-04-18T02:43:00+00:00 | 160.47 | 152.07 | 2.69 | 158.81 | 1.66 | 2 | No |
| 2001-04-18T02:44:00+00:00 | 160.07 | 152.00 | 2.72 | 158.81 | 1.25 | 3 | Yes |
| 2001-04-18T02:47:00+00:00 | 161.92 | 152.28 | 2.93 | 159.60 | 2.31 | 1 | No |
| 2001-04-18T02:49:00+00:00 | 160.93 | 152.51 | 3.22 | 160.55 | 0.38 | 1 | No |
| 2001-04-18T03:03:00+00:00 | 167.45 | 154.26 | 4.14 | 164.62 | 2.83 | 1 | No |
| 2001-04-18T03:04:00+00:00 | 166.77 | 154.37 | 4.27 | 165.05 | 1.72 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
