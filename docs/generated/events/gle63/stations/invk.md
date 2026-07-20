# GLE63 · INVK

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
| Maximum excess above threshold | 1.40 | 1.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 INVK station evidence](../../../assets/gle63/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T03:12:00+00:00 | 183.63 | 177.78 | 2.54 | 182.87 | 0.76 | 1 | No |
| 2001-12-26T03:54:00+00:00 | 183.88 | 177.38 | 3.05 | 183.49 | 0.39 | 1 | No |
| 2001-12-26T04:04:00+00:00 | 184.74 | 177.49 | 3.30 | 184.08 | 0.66 | 1 | No |
| 2001-12-26T05:33:00+00:00 | 183.74 | 177.14 | 2.60 | 182.34 | 1.40 | 1 | No |
| 2001-12-26T06:28:00+00:00 | 184.00 | 178.27 | 2.68 | 183.63 | 0.37 | 1 | No |
| 2001-12-26T07:01:00+00:00 | 183.99 | 178.70 | 2.59 | 183.89 | 0.10 | 1 | No |
| 2001-12-26T07:11:00+00:00 | 184.63 | 178.93 | 2.61 | 184.16 | 0.47 | 1 | No |
| 2001-12-26T07:49:00+00:00 | 183.42 | 178.85 | 2.25 | 183.34 | 0.08 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
