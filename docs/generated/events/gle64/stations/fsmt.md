# GLE64 · FSMT

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2002-08-24T01:34:00+00:00 | 2002-08-24T01:34:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6.18 | 6.18 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 FSMT station evidence](../../../assets/gle64/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T01:39:00+00:00 | 197.02 | 189.42 | 2.75 | 194.92 | 2.10 | 8 | No |
| 2002-08-24T01:40:00+00:00 | 198.38 | 189.66 | 2.79 | 195.23 | 3.15 | 9 | No |
| 2002-08-24T01:41:00+00:00 | 201.34 | 189.73 | 2.88 | 195.49 | 5.85 | 10 | No |
| 2002-08-24T01:42:00+00:00 | 198.43 | 189.82 | 2.98 | 195.79 | 2.64 | 11 | No |
| 2002-08-24T01:43:00+00:00 | 201.64 | 189.98 | 3.16 | 196.29 | 5.35 | 12 | No |
| 2002-08-24T01:44:00+00:00 | 203.15 | 190.20 | 3.38 | 196.97 | 6.18 | 13 | No |
| 2002-08-24T01:45:00+00:00 | 201.44 | 190.33 | 3.49 | 197.31 | 4.13 | 14 | No |
| 2002-08-24T01:46:00+00:00 | 202.08 | 190.47 | 3.64 | 197.75 | 4.33 | 15 | No |
| 2002-08-24T01:47:00+00:00 | 198.96 | 190.70 | 3.88 | 198.46 | 0.50 | 16 | No |
| 2002-08-24T01:48:00+00:00 | 202.44 | 190.87 | 3.99 | 198.85 | 3.59 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
