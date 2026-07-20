# GLE64 · APTY

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2002-08-24T01:27:00+00:00 | 2002-08-24T01:27:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 3.71 | 3.71 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 APTY station evidence](../../../assets/gle64/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-23T23:16:00+00:00 | 157.80 | 150.01 | 2.36 | 155.91 | 1.89 | 1 | No |
| 2002-08-24T01:23:00+00:00 | 158.80 | 151.05 | 2.28 | 156.76 | 2.04 | 1 | No |
| 2002-08-24T01:25:00+00:00 | 158.20 | 151.15 | 2.25 | 156.79 | 1.41 | 1 | No |
| 2002-08-24T01:26:00+00:00 | 156.90 | 151.11 | 2.15 | 156.49 | 0.41 | 2 | No |
| 2002-08-24T01:27:00+00:00 | 160.20 | 151.11 | 2.15 | 156.49 | 3.71 | 3 | Yes |
| 2002-08-24T01:28:00+00:00 | 156.60 | 151.14 | 2.12 | 156.44 | 0.16 | 4 | No |
| 2002-08-24T01:29:00+00:00 | 157.20 | 151.22 | 2.32 | 157.03 | 0.17 | 5 | No |
| 2002-08-24T01:32:00+00:00 | 159.10 | 151.48 | 2.65 | 158.11 | 0.99 | 2 | No |
| 2002-08-24T02:32:00+00:00 | 163.60 | 157.01 | 2.37 | 162.93 | 0.67 | 1 | No |
| 2002-08-24T03:35:00+00:00 | 162.40 | 155.38 | 2.53 | 161.71 | 0.69 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
