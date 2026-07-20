# GLE64 · INVK

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2002-08-24T01:37:00+00:00 | 2002-08-24T01:37:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6.06 | 6.06 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 INVK station evidence](../../../assets/gle64/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T00:05:00+00:00 | 176.23 | 169.32 | 2.66 | 174.64 | 1.59 | 1 | No |
| 2002-08-24T01:35:00+00:00 | 176.61 | 169.95 | 2.34 | 174.62 | 1.99 | 1 | No |
| 2002-08-24T01:36:00+00:00 | 175.36 | 169.93 | 2.33 | 174.59 | 0.77 | 2 | No |
| 2002-08-24T01:37:00+00:00 | 175.37 | 169.98 | 2.38 | 174.73 | 0.64 | 3 | Yes |
| 2002-08-24T01:39:00+00:00 | 181.06 | 170.04 | 2.48 | 175.00 | 6.06 | 1 | No |
| 2002-08-24T01:40:00+00:00 | 177.49 | 170.00 | 2.48 | 174.95 | 2.54 | 2 | No |
| 2002-08-24T01:42:00+00:00 | 177.20 | 170.22 | 2.70 | 175.62 | 1.58 | 1 | No |
| 2002-08-24T01:50:00+00:00 | 179.82 | 171.02 | 3.44 | 177.89 | 1.93 | 1 | No |
| 2002-08-24T01:53:00+00:00 | 181.29 | 171.22 | 3.46 | 178.13 | 3.16 | 1 | No |
| 2002-08-24T01:54:00+00:00 | 179.30 | 171.30 | 3.42 | 178.14 | 1.16 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
