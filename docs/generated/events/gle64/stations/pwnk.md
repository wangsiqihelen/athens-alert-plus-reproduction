# GLE64 · PWNK

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.4% | 99.4% |
| Complete-baseline coverage | 82.3% | 82.3% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2002-08-24T01:38:00+00:00 | 2002-08-24T01:38:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 5.81 | 5.81 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 PWNK station evidence](../../../assets/gle64/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T01:33:00+00:00 | 195.12 | 187.94 | 2.80 | 193.55 | 1.57 | 1 | No |
| 2002-08-24T01:36:00+00:00 | 198.87 | 188.20 | 2.87 | 193.94 | 4.93 | 1 | No |
| 2002-08-24T01:37:00+00:00 | 195.88 | 188.34 | 2.80 | 193.94 | 1.94 | 2 | No |
| 2002-08-24T01:38:00+00:00 | 199.93 | 188.41 | 2.85 | 194.12 | 5.81 | 3 | Yes |
| 2002-08-24T01:40:00+00:00 | 199.33 | 188.58 | 2.98 | 194.55 | 4.78 | 1 | No |
| 2002-08-24T01:42:00+00:00 | 196.48 | 188.66 | 3.21 | 195.08 | 1.40 | 1 | No |
| 2002-08-24T01:43:00+00:00 | 197.74 | 188.70 | 3.29 | 195.29 | 2.45 | 2 | No |
| 2002-08-24T01:44:00+00:00 | 196.24 | 188.83 | 3.57 | 195.96 | 0.28 | 3 | No |
| 2002-08-24T03:30:00+00:00 | 197.05 | 190.84 | 2.56 | 195.95 | 1.10 | 1 | No |
| 2002-08-24T04:21:00+00:00 | 195.24 | 188.80 | 2.69 | 194.18 | 1.06 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
