# GLE63 · NEWK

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
| Maximum excess above threshold | 1.57 | 1.57 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 NEWK station evidence](../../../assets/gle63/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T03:23:00+00:00 | 95.76 | 91.28 | 1.83 | 94.93 | 0.83 | 1 | No |
| 2001-12-26T05:15:00+00:00 | 93.92 | 90.46 | 1.58 | 93.62 | 0.30 | 1 | No |
| 2001-12-26T05:39:00+00:00 | 95.34 | 90.42 | 1.68 | 93.77 | 1.57 | 1 | No |
| 2001-12-26T06:02:00+00:00 | 95.27 | 90.88 | 1.74 | 94.35 | 0.92 | 1 | No |
| 2001-12-26T06:05:00+00:00 | 94.74 | 90.87 | 1.75 | 94.36 | 0.38 | 1 | No |
| 2001-12-26T08:01:00+00:00 | 94.69 | 91.09 | 1.34 | 93.76 | 0.93 | 1 | No |
| 2001-12-26T09:14:00+00:00 | 94.57 | 90.90 | 1.80 | 94.49 | 0.08 | 1 | No |
| 2001-12-26T09:16:00+00:00 | 94.89 | 90.82 | 1.80 | 94.41 | 0.48 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
