# GLE59 · APTY

[← Back to the GLE59 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2000-07-14T10:34:00+00:00 | 2000-07-14T10:34:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 33.70 | 33.70 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2000-07-14T10:37:00+00:00`.

## Time-series evidence

![GLE59 APTY station evidence](../../../assets/gle59/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2000-07-14T10:39:00+00:00 | 185.50 | 144.96 | 3.16 | 152.87 | 32.63 | 8 | No |
| 2000-07-14T10:40:00+00:00 | 188.00 | 145.24 | 3.62 | 154.30 | 33.70 | 9 | No |
| 2000-07-14T10:41:00+00:00 | 187.90 | 145.49 | 4.13 | 155.80 | 32.10 | 10 | No |
| 2000-07-14T10:42:00+00:00 | 189.70 | 145.86 | 5.06 | 158.51 | 31.19 | 11 | No |
| 2000-07-14T10:43:00+00:00 | 192.20 | 146.35 | 6.28 | 162.05 | 30.15 | 12 | No |
| 2000-07-14T10:44:00+00:00 | 194.10 | 147.00 | 7.71 | 166.28 | 27.82 | 13 | No |
| 2000-07-14T10:45:00+00:00 | 192.60 | 147.68 | 9.17 | 170.60 | 22.00 | 14 | No |
| 2000-07-14T10:46:00+00:00 | 194.80 | 148.48 | 10.49 | 174.69 | 20.11 | 15 | No |
| 2000-07-14T10:47:00+00:00 | 196.10 | 149.22 | 11.63 | 178.30 | 17.80 | 16 | No |
| 2000-07-14T10:48:00+00:00 | 196.00 | 149.95 | 12.74 | 181.81 | 14.19 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
