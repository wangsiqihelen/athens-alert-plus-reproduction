# GLE68 · ESOI

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.05 | 2.05 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 ESOI station evidence](../../../assets/gle68/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T08:26:00+00:00 | 172.42 | 167.78 | 1.85 | 172.42 | 0.00 | 1 | No |
| 2005-01-17T08:49:00+00:00 | 175.08 | 167.73 | 2.12 | 173.03 | 2.05 | 1 | No |
| 2005-01-17T09:15:00+00:00 | 174.44 | 167.75 | 2.28 | 173.46 | 0.98 | 1 | No |
| 2005-01-17T09:20:00+00:00 | 175.67 | 167.73 | 2.46 | 173.87 | 1.80 | 1 | No |
| 2005-01-17T10:51:00+00:00 | 174.14 | 168.42 | 2.25 | 174.05 | 0.09 | 1 | No |
| 2005-01-17T12:48:00+00:00 | 173.68 | 167.74 | 2.14 | 173.11 | 0.57 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
