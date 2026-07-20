# GLE71 · PWNK

[← Back to the GLE71 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 3 |
| First Station Alert | None | 2012-05-17T02:09:00+00:00 |
| Station Alert starts | 0 | 1 |
| Maximum excess above threshold | 3.09 | 5.16 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2012-05-17T02:00:00+00:00`.

## Time-series evidence

![GLE71 PWNK station evidence](../../../assets/gle71/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2012-05-17T00:00:00+00:00 | 224.09 | 213.84 | 4.30 | 222.45 | 1.64 | 1 | No |
| 2012-05-17T00:25:00+00:00 | 223.77 | 213.84 | 3.80 | 221.45 | 2.32 | 1 | No |
| 2012-05-17T00:26:00+00:00 | 221.78 | 213.72 | 3.86 | 221.43 | 0.35 | 2 | No |
| 2012-05-17T00:59:00+00:00 | 224.91 | 214.13 | 4.25 | 222.63 | 2.28 | 1 | No |
| 2012-05-17T02:07:00+00:00 | 225.75 | 216.03 | 3.90 | 223.84 | 1.91 | 1 | No |
| 2012-05-17T02:08:00+00:00 | 225.32 | 216.10 | 3.91 | 223.92 | 1.40 | 2 | No |
| 2012-05-17T02:18:00+00:00 | 226.80 | 216.73 | 4.31 | 225.35 | 1.45 | 2 | No |
| 2012-05-17T02:23:00+00:00 | 228.08 | 216.89 | 4.45 | 225.79 | 2.29 | 1 | No |
| 2012-05-17T02:33:00+00:00 | 229.21 | 217.95 | 4.76 | 227.47 | 1.74 | 1 | No |
| 2012-05-17T05:58:00+00:00 | 228.10 | 216.40 | 4.31 | 225.01 | 3.09 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
