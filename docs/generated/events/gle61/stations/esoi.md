# GLE61 · ESOI

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.26 | 4.26 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 ESOI station evidence](../../../assets/gle61/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T00:17:00+00:00 | 173.26 | 166.56 | 2.35 | 172.44 | 0.82 | 1 | No |
| 2001-04-18T00:23:00+00:00 | 174.16 | 166.58 | 2.46 | 172.72 | 1.44 | 1 | No |
| 2001-04-18T01:57:00+00:00 | 174.38 | 166.87 | 2.48 | 173.06 | 1.32 | 1 | No |
| 2001-04-18T04:06:00+00:00 | 177.54 | 167.43 | 2.34 | 173.28 | 4.26 | 1 | No |
| 2001-04-18T04:10:00+00:00 | 173.66 | 167.46 | 2.29 | 173.18 | 0.48 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
