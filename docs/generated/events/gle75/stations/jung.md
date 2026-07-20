# GLE75 · JUNG

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -4.76 | -4.76 |

## Athens comparison

- Station-specific `n_sigma`: `4.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 JUNG station evidence](../../../assets/gle75/stations/jung.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:20:00+00:00 | 153.79 | 148.87 | 2.29 | 159.18 | -5.39 | 0 | No |
| 2024-06-08T02:25:00+00:00 | 152.92 | 148.78 | 2.15 | 158.44 | -5.52 | 0 | No |
| 2024-06-08T02:59:00+00:00 | 152.53 | 149.11 | 1.95 | 157.91 | -5.39 | 0 | No |
| 2024-06-08T03:08:00+00:00 | 152.88 | 149.09 | 1.97 | 157.97 | -5.10 | 0 | No |
| 2024-06-08T03:25:00+00:00 | 151.68 | 148.97 | 1.88 | 157.42 | -5.74 | 0 | No |
| 2024-06-08T03:30:00+00:00 | 151.85 | 148.87 | 1.81 | 156.99 | -5.15 | 0 | No |
| 2024-06-08T03:35:00+00:00 | 151.51 | 148.85 | 1.71 | 156.57 | -5.06 | 0 | No |
| 2024-06-08T03:39:00+00:00 | 151.89 | 148.99 | 1.73 | 156.79 | -4.89 | 0 | No |
| 2024-06-08T03:52:00+00:00 | 152.18 | 149.10 | 1.74 | 156.94 | -4.76 | 0 | No |
| 2024-06-08T03:55:00+00:00 | 151.68 | 149.02 | 1.75 | 156.90 | -5.22 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
