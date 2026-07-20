# GLE64 · KERG

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 83.4% | 83.4% |
| Complete-baseline coverage | 65.4% | 65.4% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 6.27 | 6.27 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 KERG station evidence](../../../assets/gle64/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T01:28:00+00:00 | 202.25 | 192.79 | 2.28 | 198.47 | 3.78 | 1 | No |
| 2002-08-24T01:31:00+00:00 | 200.28 | 192.93 | 2.32 | 198.74 | 1.54 | 1 | No |
| 2002-08-24T01:32:00+00:00 | 202.25 | 193.00 | 2.33 | 198.83 | 3.43 | 2 | No |
| 2002-08-24T01:35:00+00:00 | 202.25 | 193.17 | 2.69 | 199.89 | 2.36 | 1 | No |
| 2002-08-24T01:36:00+00:00 | 206.19 | 193.19 | 2.69 | 199.93 | 6.27 | 2 | No |
| 2002-08-24T01:40:00+00:00 | 201.60 | 193.44 | 3.10 | 201.19 | 0.41 | 1 | No |
| 2002-08-24T01:41:00+00:00 | 202.91 | 193.55 | 3.29 | 201.77 | 1.14 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
