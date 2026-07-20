# GLE60 · ESOI

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 3.06 | 3.06 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 ESOI station evidence](../../../assets/gle60/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T10:03:00+00:00 | 169.51 | 163.71 | 2.23 | 169.28 | 0.23 | 1 | No |
| 2001-04-15T10:38:00+00:00 | 171.42 | 164.03 | 2.28 | 169.73 | 1.69 | 1 | No |
| 2001-04-15T11:55:00+00:00 | 170.18 | 164.01 | 2.38 | 169.96 | 0.22 | 1 | No |
| 2001-04-15T13:11:00+00:00 | 172.73 | 163.93 | 2.29 | 169.67 | 3.06 | 1 | No |
| 2001-04-15T15:34:00+00:00 | 171.15 | 164.30 | 2.28 | 170.00 | 1.15 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
