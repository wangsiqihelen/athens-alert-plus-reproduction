# GLE64 · MCMU

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 13 | 13 |
| First Station Alert | 2002-08-24T01:35:00+00:00 | 2002-08-24T01:35:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 8.70 | 8.90 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 MCMU station evidence](../../../assets/gle64/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T01:36:00+00:00 | 243.24 | 231.10 | 3.09 | 237.28 | 5.96 | 4 | No |
| 2002-08-24T01:37:00+00:00 | 240.84 | 231.10 | 3.08 | 237.26 | 3.58 | 5 | No |
| 2002-08-24T01:38:00+00:00 | 241.55 | 231.31 | 3.07 | 237.44 | 4.11 | 6 | No |
| 2002-08-24T01:39:00+00:00 | 244.90 | 231.43 | 3.32 | 238.06 | 6.84 | 7 | No |
| 2002-08-24T01:40:00+00:00 | 247.34 | 231.59 | 3.53 | 238.64 | 8.70 | 8 | No |
| 2002-08-24T01:41:00+00:00 | 246.68 | 231.84 | 3.88 | 239.60 | 7.08 | 9 | No |
| 2002-08-24T01:42:00+00:00 | 244.99 | 232.11 | 4.09 | 240.30 | 4.69 | 10 | No |
| 2002-08-24T01:43:00+00:00 | 246.43 | 232.25 | 4.25 | 240.74 | 5.69 | 11 | No |
| 2002-08-24T01:44:00+00:00 | 247.48 | 232.42 | 4.41 | 241.24 | 6.24 | 12 | No |
| 2002-08-24T01:45:00+00:00 | 244.28 | 232.70 | 4.65 | 242.01 | 2.27 | 13 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
