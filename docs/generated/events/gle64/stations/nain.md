# GLE64 · NAIN

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.78 | 4.78 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 NAIN station evidence](../../../assets/gle64/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T00:27:00+00:00 | 194.48 | 188.02 | 2.48 | 194.23 | 0.25 | 1 | No |
| 2002-08-24T01:32:00+00:00 | 197.80 | 187.68 | 3.34 | 196.02 | 1.78 | 1 | No |
| 2002-08-24T01:33:00+00:00 | 198.10 | 187.56 | 3.22 | 195.60 | 2.50 | 2 | No |
| 2002-08-24T01:35:00+00:00 | 200.61 | 187.61 | 3.29 | 195.83 | 4.78 | 1 | No |
| 2002-08-24T01:37:00+00:00 | 197.35 | 187.91 | 3.26 | 196.08 | 1.27 | 1 | No |
| 2002-08-24T01:38:00+00:00 | 197.01 | 188.13 | 3.48 | 196.83 | 0.18 | 2 | No |
| 2002-08-24T01:44:00+00:00 | 200.48 | 188.82 | 4.40 | 199.82 | 0.66 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
