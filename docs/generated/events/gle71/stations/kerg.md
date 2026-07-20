# GLE71 · KERG

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.60 | 3.60 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 KERG station evidence](../../../assets/gle71/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T00:47:00+00:00 | 229.83 | 222.85 | 2.79 | 229.83 | 0.01 | 1 | No |
| 2012-05-17T01:43:00+00:00 | 229.60 | 222.36 | 2.45 | 228.49 | 1.11 | 1 | No |
| 2012-05-17T01:57:00+00:00 | 230.20 | 222.58 | 2.43 | 228.67 | 1.53 | 1 | No |
| 2012-05-17T02:05:00+00:00 | 230.06 | 222.87 | 2.65 | 229.49 | 0.58 | 1 | No |
| 2012-05-17T02:07:00+00:00 | 233.45 | 222.99 | 2.74 | 229.85 | 3.60 | 1 | No |
| 2012-05-17T02:19:00+00:00 | 233.08 | 224.05 | 3.41 | 232.57 | 0.51 | 1 | No |
| 2012-05-17T02:24:00+00:00 | 233.69 | 224.66 | 3.51 | 233.42 | 0.26 | 1 | No |
| 2012-05-17T03:30:00+00:00 | 235.00 | 227.87 | 2.54 | 234.22 | 0.78 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
