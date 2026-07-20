# GLE63 · ESOI

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.31 | 1.31 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 ESOI station evidence](../../../assets/gle63/stations/esoi.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T04:48:00+00:00 | 175.52 | 169.45 | 2.42 | 175.49 | 0.03 | 1 | No |
| 2001-12-26T08:02:00+00:00 | 175.04 | 169.08 | 2.13 | 174.40 | 0.64 | 1 | No |
| 2001-12-26T09:42:00+00:00 | 176.39 | 168.71 | 2.55 | 175.08 | 1.31 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
