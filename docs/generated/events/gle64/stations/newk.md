# GLE64 · NEWK

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.57 | 2.58 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 NEWK station evidence](../../../assets/gle64/stations/newk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-23T23:17:00+00:00 | 89.33 | 85.92 | 1.55 | 89.01 | 0.32 | 1 | No |
| 2002-08-24T00:22:00+00:00 | 89.32 | 85.95 | 1.47 | 88.88 | 0.44 | 1 | No |
| 2002-08-24T00:50:00+00:00 | 89.32 | 85.81 | 1.53 | 88.88 | 0.44 | 1 | No |
| 2002-08-24T01:15:00+00:00 | 89.05 | 85.40 | 1.57 | 88.54 | 0.51 | 1 | No |
| 2002-08-24T01:42:00+00:00 | 88.95 | 85.43 | 1.51 | 88.45 | 0.50 | 1 | No |
| 2002-08-24T01:43:00+00:00 | 89.78 | 85.46 | 1.51 | 88.47 | 1.31 | 2 | No |
| 2002-08-24T03:31:00+00:00 | 91.28 | 85.31 | 1.70 | 88.71 | 2.57 | 1 | No |
| 2002-08-24T03:34:00+00:00 | 89.05 | 85.20 | 1.73 | 88.66 | 0.39 | 1 | No |
| 2002-08-24T04:19:00+00:00 | 90.04 | 85.34 | 1.84 | 89.02 | 1.02 | 1 | No |
| 2002-08-24T04:21:00+00:00 | 89.58 | 85.38 | 1.86 | 89.10 | 0.48 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
