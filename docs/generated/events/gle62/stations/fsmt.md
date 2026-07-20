# GLE62 · FSMT

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 6 | 6 |
| First Station Alert | 2001-11-04T16:49:00+00:00 | 2001-11-04T16:49:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 8.25 | 8.25 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 FSMT station evidence](../../../assets/gle62/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T16:48:00+00:00 | 205.04 | 198.46 | 2.47 | 203.39 | 1.65 | 2 | No |
| 2001-11-04T16:49:00+00:00 | 205.50 | 198.48 | 2.48 | 203.43 | 2.07 | 3 | Yes |
| 2001-11-04T16:50:00+00:00 | 207.83 | 198.48 | 2.48 | 203.43 | 4.40 | 4 | No |
| 2001-11-04T16:51:00+00:00 | 208.02 | 198.53 | 2.54 | 203.60 | 4.42 | 5 | No |
| 2001-11-04T16:52:00+00:00 | 210.31 | 198.52 | 2.54 | 203.59 | 6.72 | 6 | No |
| 2001-11-04T16:55:00+00:00 | 207.73 | 198.77 | 2.78 | 204.33 | 3.40 | 2 | No |
| 2001-11-04T16:56:00+00:00 | 205.84 | 198.92 | 3.02 | 204.95 | 0.89 | 3 | No |
| 2001-11-04T16:57:00+00:00 | 210.14 | 199.07 | 3.24 | 205.55 | 4.59 | 4 | No |
| 2001-11-04T17:01:00+00:00 | 208.11 | 199.83 | 3.94 | 207.70 | 0.41 | 3 | No |
| 2001-11-04T17:02:00+00:00 | 209.66 | 199.98 | 3.99 | 207.97 | 1.69 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
