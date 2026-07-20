# GLE69 · ESOI

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 8.06 | 8.06 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 ESOI station evidence](../../../assets/gle69/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T03:01:00+00:00 | 164.12 | 150.73 | 2.13 | 156.06 | 8.06 | 1 | No |
| 2005-01-20T03:06:00+00:00 | 156.48 | 150.64 | 2.21 | 156.16 | 0.32 | 1 | No |
| 2005-01-20T05:25:00+00:00 | 157.58 | 151.30 | 2.48 | 157.49 | 0.09 | 1 | No |
| 2005-01-20T07:20:00+00:00 | 158.04 | 152.24 | 2.31 | 158.02 | 0.02 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
