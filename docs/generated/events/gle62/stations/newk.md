# GLE62 · NEWK

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.59 | 2.59 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 NEWK station evidence](../../../assets/gle62/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T13:30:00+00:00 | 94.55 | 90.95 | 1.56 | 94.06 | 0.49 | 1 | No |
| 2001-11-04T15:13:00+00:00 | 95.54 | 91.22 | 1.83 | 94.88 | 0.66 | 1 | No |
| 2001-11-04T15:52:00+00:00 | 96.98 | 91.35 | 1.70 | 94.75 | 2.23 | 1 | No |
| 2001-11-04T16:28:00+00:00 | 96.87 | 91.43 | 1.99 | 95.41 | 1.46 | 1 | No |
| 2001-11-04T17:38:00+00:00 | 95.22 | 91.71 | 1.68 | 95.06 | 0.16 | 1 | No |
| 2001-11-04T17:44:00+00:00 | 96.39 | 91.89 | 1.69 | 95.27 | 1.12 | 1 | No |
| 2001-11-04T17:51:00+00:00 | 97.96 | 92.02 | 1.67 | 95.37 | 2.59 | 1 | No |
| 2001-11-04T19:26:00+00:00 | 96.16 | 91.52 | 1.70 | 94.92 | 1.24 | 1 | No |
| 2001-11-04T19:28:00+00:00 | 95.44 | 91.53 | 1.69 | 94.92 | 0.52 | 1 | No |
| 2001-11-04T20:44:00+00:00 | 96.74 | 91.44 | 1.67 | 94.77 | 1.97 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
