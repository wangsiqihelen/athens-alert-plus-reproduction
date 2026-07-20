# GLE62 · INVK

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 99.8% | 99.8% |
| Complete-baseline coverage | 87.3% | 87.3% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2001-11-04T16:58:00+00:00 | 2001-11-04T16:58:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 4.71 | 4.71 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 INVK station evidence](../../../assets/gle62/stations/invk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T15:37:00+00:00 | 182.81 | 176.50 | 2.36 | 181.21 | 1.60 | 1 | No |
| 2001-11-04T16:41:00+00:00 | 184.21 | 176.80 | 2.69 | 182.18 | 2.03 | 1 | No |
| 2001-11-04T16:45:00+00:00 | 183.47 | 176.94 | 2.65 | 182.24 | 1.23 | 2 | No |
| 2001-11-04T16:49:00+00:00 | 187.00 | 177.20 | 2.83 | 182.86 | 4.14 | 2 | No |
| 2001-11-04T16:53:00+00:00 | 187.04 | 177.45 | 3.06 | 183.56 | 3.48 | 1 | No |
| 2001-11-04T16:56:00+00:00 | 189.13 | 177.81 | 3.31 | 184.42 | 4.71 | 1 | No |
| 2001-11-04T16:57:00+00:00 | 186.56 | 177.88 | 3.36 | 184.61 | 1.95 | 2 | No |
| 2001-11-04T16:58:00+00:00 | 188.37 | 177.99 | 3.41 | 184.82 | 3.55 | 3 | Yes |
| 2001-11-04T17:01:00+00:00 | 187.84 | 178.40 | 3.59 | 185.59 | 2.25 | 2 | No |
| 2001-11-04T17:07:00+00:00 | 189.02 | 179.36 | 4.28 | 187.92 | 1.10 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
