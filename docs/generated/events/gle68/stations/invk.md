# GLE68 · INVK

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
| Maximum excess above threshold | 3.74 | 3.74 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 INVK station evidence](../../../assets/gle68/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T06:05:00+00:00 | 190.96 | 184.28 | 2.58 | 189.44 | 1.52 | 1 | No |
| 2005-01-17T06:08:00+00:00 | 190.28 | 184.07 | 2.78 | 189.64 | 0.64 | 1 | No |
| 2005-01-17T07:09:00+00:00 | 190.78 | 183.84 | 2.99 | 189.82 | 0.96 | 1 | No |
| 2005-01-17T07:12:00+00:00 | 190.35 | 183.59 | 2.83 | 189.25 | 1.10 | 1 | No |
| 2005-01-17T08:46:00+00:00 | 190.11 | 183.90 | 2.65 | 189.20 | 0.91 | 1 | No |
| 2005-01-17T10:10:00+00:00 | 189.30 | 183.61 | 2.44 | 188.50 | 0.80 | 1 | No |
| 2005-01-17T10:52:00+00:00 | 189.39 | 183.31 | 2.64 | 188.59 | 0.80 | 1 | No |
| 2005-01-17T10:56:00+00:00 | 190.14 | 183.21 | 2.74 | 188.68 | 1.46 | 1 | No |
| 2005-01-17T13:24:00+00:00 | 189.19 | 178.76 | 3.34 | 185.45 | 3.74 | 1 | No |
| 2005-01-17T13:33:00+00:00 | 186.82 | 178.63 | 3.10 | 184.83 | 1.99 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
