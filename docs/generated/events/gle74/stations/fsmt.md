# GLE74 · FSMT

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
| Maximum excess above threshold | 2.15 | 2.21 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-05-11T01:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE74 FSMT station evidence](../../../assets/gle74/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-05-11T02:14:00+00:00 | 188.91 | 183.13 | 2.05 | 187.23 | 1.68 | 1 | No |
| 2024-05-11T02:20:00+00:00 | 188.89 | 183.24 | 2.05 | 187.34 | 1.55 | 1 | No |
| 2024-05-11T02:26:00+00:00 | 188.58 | 183.50 | 2.02 | 187.54 | 1.04 | 1 | No |
| 2024-05-11T03:04:00+00:00 | 189.99 | 184.57 | 2.16 | 188.89 | 1.10 | 1 | No |
| 2024-05-11T03:06:00+00:00 | 190.37 | 184.56 | 2.22 | 189.00 | 1.37 | 1 | No |
| 2024-05-11T03:13:00+00:00 | 190.40 | 184.89 | 2.41 | 189.71 | 0.69 | 1 | No |
| 2024-05-11T03:14:00+00:00 | 191.91 | 184.95 | 2.41 | 189.76 | 2.15 | 2 | No |
| 2024-05-11T03:16:00+00:00 | 191.32 | 185.09 | 2.34 | 189.77 | 1.55 | 1 | No |
| 2024-05-11T03:27:00+00:00 | 191.97 | 185.64 | 2.54 | 190.71 | 1.26 | 2 | No |
| 2024-05-11T03:32:00+00:00 | 191.79 | 185.88 | 2.68 | 191.25 | 0.54 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
