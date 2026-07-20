# GLE64 · OULU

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
| Maximum excess above threshold | 3.16 | 3.16 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 OULU station evidence](../../../assets/gle64/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-23T23:09:00+00:00 | 97.99 | 93.22 | 1.83 | 96.88 | 1.11 | 1 | No |
| 2002-08-23T23:38:00+00:00 | 99.92 | 92.94 | 1.91 | 96.76 | 3.16 | 1 | No |
| 2002-08-24T00:46:00+00:00 | 98.57 | 93.12 | 2.24 | 97.59 | 0.98 | 1 | No |
| 2002-08-24T01:29:00+00:00 | 99.68 | 93.85 | 2.07 | 98.00 | 1.68 | 1 | No |
| 2002-08-24T01:33:00+00:00 | 100.02 | 93.92 | 2.03 | 97.98 | 2.04 | 2 | No |
| 2002-08-24T01:35:00+00:00 | 99.42 | 94.05 | 2.19 | 98.43 | 0.99 | 1 | No |
| 2002-08-24T01:37:00+00:00 | 100.45 | 94.16 | 2.25 | 98.66 | 1.79 | 1 | No |
| 2002-08-24T01:42:00+00:00 | 100.41 | 94.53 | 2.43 | 99.40 | 1.02 | 1 | No |
| 2002-08-24T01:49:00+00:00 | 101.97 | 94.90 | 2.67 | 100.24 | 1.73 | 1 | No |
| 2002-08-24T03:58:00+00:00 | 101.22 | 95.35 | 2.25 | 99.86 | 1.35 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
