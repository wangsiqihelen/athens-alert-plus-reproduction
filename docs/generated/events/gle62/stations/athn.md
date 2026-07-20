# GLE62 · ATHN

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
| Maximum excess above threshold | 1.17 | 1.17 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 ATHN station evidence](../../../assets/gle62/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T13:58:00+00:00 | 57.90 | 53.07 | 1.53 | 56.89 | 1.01 | 1 | No |
| 2001-11-04T15:47:00+00:00 | 57.65 | 53.09 | 1.48 | 56.80 | 0.85 | 1 | No |
| 2001-11-04T16:27:00+00:00 | 57.28 | 53.10 | 1.52 | 56.91 | 0.38 | 1 | No |
| 2001-11-04T17:15:00+00:00 | 57.43 | 53.13 | 1.47 | 56.81 | 0.62 | 1 | No |
| 2001-11-04T20:49:00+00:00 | 57.85 | 53.00 | 1.48 | 56.70 | 1.15 | 1 | No |
| 2001-11-04T20:51:00+00:00 | 57.87 | 53.03 | 1.47 | 56.70 | 1.17 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
