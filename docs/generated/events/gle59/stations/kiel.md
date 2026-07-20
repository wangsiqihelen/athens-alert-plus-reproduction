# GLE59 · KIEL

[← Back to the GLE59 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 9 | 9 |
| First Station Alert | 2000-07-14T10:40:00+00:00 | 2000-07-14T10:40:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.44 | 7.44 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2000-07-14T10:37:00+00:00`.

## Time-series evidence

![GLE59 KIEL station evidence](../../../assets/gle59/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2000-07-14T10:38:00+00:00 | 151.08 | 142.79 | 2.50 | 149.03 | 2.05 | 1 | No |
| 2000-07-14T10:39:00+00:00 | 152.07 | 142.77 | 2.45 | 148.90 | 3.16 | 2 | No |
| 2000-07-14T10:40:00+00:00 | 152.78 | 142.79 | 2.49 | 149.00 | 3.78 | 3 | Yes |
| 2000-07-14T10:41:00+00:00 | 156.55 | 142.86 | 2.50 | 149.11 | 7.44 | 4 | No |
| 2000-07-14T10:42:00+00:00 | 154.43 | 142.90 | 2.52 | 149.20 | 5.24 | 5 | No |
| 2000-07-14T10:43:00+00:00 | 154.63 | 142.98 | 2.56 | 149.39 | 5.25 | 6 | No |
| 2000-07-14T10:44:00+00:00 | 153.20 | 143.12 | 2.77 | 150.04 | 3.16 | 7 | No |
| 2000-07-14T10:45:00+00:00 | 155.60 | 143.30 | 2.99 | 150.77 | 4.83 | 8 | No |
| 2000-07-14T10:46:00+00:00 | 156.27 | 143.52 | 3.18 | 151.48 | 4.79 | 9 | No |
| 2000-07-14T10:49:00+00:00 | 158.07 | 144.09 | 4.07 | 154.27 | 3.80 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
