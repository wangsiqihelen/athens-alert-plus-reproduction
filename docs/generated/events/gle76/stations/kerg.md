# GLE76 · KERG

[← Back to the GLE76 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 0.97 | 0.97 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-11-21T18:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE76 KERG station evidence](../../../assets/gle76/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-11-21T18:37:00+00:00 | 204.85 | 198.39 | 2.35 | 204.28 | 0.58 | 1 | No |
| 2024-11-21T18:55:00+00:00 | 206.23 | 199.33 | 2.43 | 205.41 | 0.82 | 1 | No |
| 2024-11-21T18:56:00+00:00 | 205.84 | 199.34 | 2.45 | 205.46 | 0.38 | 2 | No |
| 2024-11-21T18:59:00+00:00 | 206.65 | 199.48 | 2.48 | 205.67 | 0.97 | 1 | No |
| 2024-11-21T19:00:00+00:00 | 206.44 | 199.49 | 2.49 | 205.71 | 0.73 | 2 | No |
| 2024-11-21T19:03:00+00:00 | 207.46 | 199.88 | 2.72 | 206.69 | 0.77 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
