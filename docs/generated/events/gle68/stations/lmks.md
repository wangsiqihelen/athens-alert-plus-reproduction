# GLE68 · LMKS

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.51 | 4.51 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 LMKS station evidence](../../../assets/gle68/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T07:00:00+00:00 | 442.52 | 432.98 | 3.55 | 441.87 | 0.65 | 1 | No |
| 2005-01-17T07:09:00+00:00 | 444.33 | 433.20 | 3.86 | 442.85 | 1.49 | 1 | No |
| 2005-01-17T07:11:00+00:00 | 443.60 | 433.52 | 3.90 | 443.26 | 0.34 | 1 | No |
| 2005-01-17T10:33:00+00:00 | 448.15 | 436.09 | 3.90 | 445.84 | 2.31 | 1 | No |
| 2005-01-17T10:40:00+00:00 | 448.02 | 436.55 | 4.26 | 447.19 | 0.83 | 1 | No |
| 2005-01-17T10:42:00+00:00 | 451.82 | 436.34 | 4.39 | 447.31 | 4.51 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
