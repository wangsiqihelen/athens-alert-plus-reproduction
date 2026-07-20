# GLE60 · FSMT

[← Back to the GLE60 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-15T13:58:00+00:00 | 2001-04-15T13:58:00+00:00 |
| Station Alert starts | 3 | 3 |
| Maximum excess above threshold | 55.00 | 55.00 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-15T13:59:00+00:00`.

## Time-series evidence

![GLE60 FSMT station evidence](../../../assets/gle60/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-15T14:07:00+00:00 | 257.92 | 187.47 | 11.33 | 210.14 | 47.78 | 12 | No |
| 2001-04-15T14:08:00+00:00 | 261.06 | 188.44 | 13.42 | 215.29 | 45.77 | 13 | No |
| 2001-04-15T14:09:00+00:00 | 266.05 | 189.48 | 15.34 | 220.16 | 45.89 | 14 | No |
| 2001-04-15T14:10:00+00:00 | 274.04 | 190.61 | 17.21 | 225.03 | 49.01 | 15 | No |
| 2001-04-15T14:11:00+00:00 | 273.40 | 191.86 | 18.99 | 229.84 | 43.56 | 16 | No |
| 2001-04-15T14:12:00+00:00 | 280.23 | 193.03 | 20.60 | 234.23 | 46.00 | 17 | No |
| 2001-04-15T14:25:00+00:00 | 313.34 | 214.05 | 41.22 | 296.50 | 16.84 | 12 | No |
| 2001-04-15T14:26:00+00:00 | 316.65 | 216.09 | 42.72 | 301.53 | 15.12 | 13 | No |
| 2001-04-15T14:27:00+00:00 | 313.16 | 218.14 | 44.08 | 306.30 | 6.86 | 14 | No |
| 2001-04-15T14:28:00+00:00 | 312.72 | 220.24 | 45.43 | 311.09 | 1.63 | 15 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
