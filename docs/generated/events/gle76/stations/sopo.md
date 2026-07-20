# GLE76 · SOPO

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.42 | 2.54 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 SOPO station evidence](../../../assets/gle76/stations/sopo.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:20:00+00:00 | 259.25 | 253.11 | 2.43 | 259.19 | 0.06 | 1 | No |
| 2024-11-21T18:22:00+00:00 | 260.02 | 253.11 | 2.38 | 259.07 | 0.95 | 1 | No |
| 2024-11-21T18:27:00+00:00 | 260.48 | 253.38 | 2.52 | 259.69 | 0.79 | 1 | No |
| 2024-11-21T18:39:00+00:00 | 263.82 | 253.90 | 3.00 | 261.40 | 2.42 | 1 | No |
| 2024-11-21T18:52:00+00:00 | 264.49 | 255.02 | 3.48 | 263.73 | 0.76 | 1 | No |
| 2024-11-21T20:08:00+00:00 | 264.40 | 257.51 | 2.45 | 263.63 | 0.77 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
