# GLE66 · ATHN

[← Back to the GLE66 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.15 | 1.15 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-29T21:17:00+00:00`.

## Time-series evidence

![GLE66 ATHN station evidence](../../../assets/gle66/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-29T18:21:00+00:00 | 47.60 | 43.44 | 1.64 | 47.54 | 0.06 | 1 | No |
| 2003-10-29T18:26:00+00:00 | 48.52 | 43.53 | 1.53 | 47.37 | 1.15 | 1 | No |
| 2003-10-29T18:41:00+00:00 | 48.85 | 43.99 | 1.64 | 48.10 | 0.75 | 1 | No |
| 2003-10-29T20:47:00+00:00 | 49.32 | 45.92 | 1.29 | 49.14 | 0.18 | 1 | No |
| 2003-10-29T21:41:00+00:00 | 50.20 | 45.78 | 1.71 | 50.06 | 0.14 | 1 | No |
| 2003-10-29T23:11:00+00:00 | 50.38 | 45.37 | 1.66 | 49.52 | 0.86 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
