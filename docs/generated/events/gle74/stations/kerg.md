# GLE74 · KERG

[← Back to the GLE74 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.36 | 2.03 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 KERG station evidence](../../../assets/gle74/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T01:50:00+00:00 | 130.14 | 124.50 | 2.16 | 129.91 | 0.23 | 1 | No |
| 2024-05-11T01:51:00+00:00 | 130.14 | 124.51 | 2.16 | 129.91 | 0.23 | 2 | No |
| 2024-05-11T01:54:00+00:00 | 130.14 | 124.53 | 2.09 | 129.76 | 0.38 | 1 | No |
| 2024-05-11T02:43:00+00:00 | 134.94 | 127.08 | 2.60 | 133.58 | 1.36 | 1 | No |
| 2024-05-11T02:50:00+00:00 | 135.63 | 127.78 | 2.64 | 134.38 | 1.25 | 1 | No |
| 2024-05-11T02:53:00+00:00 | 135.77 | 128.15 | 2.54 | 134.49 | 1.28 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
