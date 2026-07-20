# GLE71 · TERA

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
| Maximum excess above threshold | 1.40 | 1.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 TERA station evidence](../../../assets/gle71/stations/tera.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T01:47:00+00:00 | 121.60 | 116.25 | 1.77 | 120.67 | 0.93 | 1 | No |
| 2012-05-17T02:12:00+00:00 | 122.81 | 116.38 | 2.01 | 121.41 | 1.40 | 1 | No |
| 2012-05-17T02:23:00+00:00 | 123.03 | 116.41 | 2.21 | 121.93 | 1.10 | 1 | No |
| 2012-05-17T02:42:00+00:00 | 123.64 | 116.84 | 2.42 | 122.91 | 0.74 | 1 | No |
| 2012-05-17T02:50:00+00:00 | 124.65 | 117.40 | 2.74 | 124.26 | 0.39 | 1 | No |
| 2012-05-17T03:18:00+00:00 | 124.84 | 118.95 | 2.30 | 124.71 | 0.13 | 1 | No |
| 2012-05-17T05:41:00+00:00 | 123.86 | 118.36 | 2.02 | 123.41 | 0.44 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
