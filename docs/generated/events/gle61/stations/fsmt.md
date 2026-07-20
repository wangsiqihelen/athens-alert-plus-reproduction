# GLE61 · FSMT

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2001-04-18T03:57:00+00:00 | 2001-04-18T03:57:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 5.74 | 5.74 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 FSMT station evidence](../../../assets/gle61/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T03:56:00+00:00 | 201.28 | 195.11 | 2.47 | 200.04 | 1.24 | 2 | No |
| 2001-04-18T03:57:00+00:00 | 200.82 | 195.28 | 2.52 | 200.31 | 0.51 | 3 | Yes |
| 2001-04-18T03:58:00+00:00 | 201.37 | 195.34 | 2.55 | 200.44 | 0.93 | 4 | No |
| 2001-04-18T04:14:00+00:00 | 205.65 | 196.79 | 3.38 | 203.56 | 2.09 | 2 | No |
| 2001-04-18T04:15:00+00:00 | 204.74 | 196.86 | 3.40 | 203.65 | 1.09 | 3 | Yes |
| 2001-04-18T04:16:00+00:00 | 209.48 | 196.91 | 3.41 | 203.74 | 5.74 | 4 | No |
| 2001-04-18T04:17:00+00:00 | 204.64 | 197.03 | 3.44 | 203.92 | 0.72 | 5 | No |
| 2001-04-18T04:22:00+00:00 | 209.16 | 197.84 | 3.98 | 205.80 | 3.36 | 2 | No |
| 2001-04-18T04:23:00+00:00 | 209.60 | 198.07 | 3.97 | 206.01 | 3.59 | 3 | No |
| 2001-04-18T04:24:00+00:00 | 207.16 | 198.20 | 4.02 | 206.25 | 0.91 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
