# GLE75 · SOPB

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
| Maximum excess above threshold | -0.64 | -0.15 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 SOPB station evidence](../../../assets/gle75/stations/sopb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:18:00+00:00 | 127.80 | 124.80 | 1.58 | 128.76 | -0.96 | 0 | No |
| 2024-06-08T02:20:00+00:00 | 128.32 | 124.90 | 1.62 | 128.96 | -0.64 | 0 | No |
| 2024-06-08T02:23:00+00:00 | 128.29 | 124.91 | 1.64 | 129.00 | -0.71 | 0 | No |
| 2024-06-08T02:27:00+00:00 | 128.45 | 125.09 | 1.71 | 129.36 | -0.91 | 0 | No |
| 2024-06-08T02:31:00+00:00 | 128.02 | 125.21 | 1.78 | 129.66 | -1.64 | 0 | No |
| 2024-06-08T02:43:00+00:00 | 129.56 | 125.55 | 1.90 | 130.29 | -0.73 | 0 | No |
| 2024-06-08T02:56:00+00:00 | 128.89 | 126.25 | 1.57 | 130.17 | -1.28 | 0 | No |
| 2024-06-08T02:58:00+00:00 | 128.73 | 126.33 | 1.52 | 130.14 | -1.41 | 0 | No |
| 2024-06-08T03:16:00+00:00 | 128.42 | 126.79 | 1.30 | 130.03 | -1.61 | 0 | No |
| 2024-06-08T03:17:00+00:00 | 128.61 | 126.80 | 1.29 | 130.03 | -1.42 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
