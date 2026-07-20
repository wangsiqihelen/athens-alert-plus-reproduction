# GLE68 · NAIN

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

![GLE68 NAIN station evidence](../../../assets/gle68/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T06:49:00+00:00 | 210.92 | 202.81 | 2.90 | 210.07 | 0.85 | 1 | No |
| 2005-01-17T06:54:00+00:00 | 210.36 | 202.87 | 2.95 | 210.25 | 0.11 | 1 | No |
| 2005-01-17T09:07:00+00:00 | 211.11 | 202.63 | 2.72 | 209.43 | 1.68 | 1 | No |
| 2005-01-17T09:20:00+00:00 | 210.36 | 202.73 | 2.98 | 210.18 | 0.18 | 1 | No |
| 2005-01-17T09:31:00+00:00 | 211.13 | 202.79 | 3.07 | 210.45 | 0.68 | 1 | No |
| 2005-01-17T10:51:00+00:00 | 208.35 | 199.93 | 3.01 | 207.45 | 0.90 | 1 | No |
| 2005-01-17T11:21:00+00:00 | 210.25 | 200.25 | 3.18 | 208.20 | 2.05 | 1 | No |
| 2005-01-17T11:30:00+00:00 | 209.77 | 200.92 | 3.41 | 209.45 | 0.32 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
