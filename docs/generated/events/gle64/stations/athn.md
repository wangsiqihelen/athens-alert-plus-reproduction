# GLE64 · ATHN

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.70 | 1.70 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 ATHN station evidence](../../../assets/gle64/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-23T23:32:00+00:00 | 53.20 | 49.53 | 1.45 | 53.16 | 0.04 | 1 | No |
| 2002-08-24T00:31:00+00:00 | 52.98 | 49.67 | 1.32 | 52.96 | 0.02 | 1 | No |
| 2002-08-24T00:43:00+00:00 | 54.62 | 49.74 | 1.27 | 52.92 | 1.70 | 1 | No |
| 2002-08-24T01:17:00+00:00 | 53.28 | 49.70 | 1.35 | 53.08 | 0.21 | 1 | No |
| 2002-08-24T02:24:00+00:00 | 54.25 | 49.92 | 1.37 | 53.35 | 0.90 | 1 | No |
| 2002-08-24T03:36:00+00:00 | 53.75 | 50.29 | 1.28 | 53.49 | 0.26 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
