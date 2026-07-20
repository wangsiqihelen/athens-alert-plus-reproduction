# GLE69 · KERG

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2005-01-20T06:55:00+00:00 | 2005-01-20T06:55:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 264.80 | 264.80 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 KERG station evidence](../../../assets/gle69/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T07:00:00+00:00 | 406.82 | 187.64 | 4.11 | 197.91 | 208.91 | 8 | No |
| 2005-01-20T07:01:00+00:00 | 426.22 | 188.26 | 6.41 | 204.29 | 221.93 | 9 | No |
| 2005-01-20T07:02:00+00:00 | 461.38 | 189.51 | 11.36 | 217.91 | 243.48 | 10 | No |
| 2005-01-20T07:03:00+00:00 | 492.30 | 191.43 | 18.33 | 237.24 | 255.06 | 11 | No |
| 2005-01-20T07:04:00+00:00 | 526.25 | 194.07 | 26.96 | 261.46 | 264.80 | 12 | No |
| 2005-01-20T07:05:00+00:00 | 531.71 | 197.33 | 36.40 | 288.34 | 243.38 | 13 | No |
| 2005-01-20T07:06:00+00:00 | 529.96 | 201.04 | 45.30 | 314.29 | 215.68 | 14 | No |
| 2005-01-20T07:07:00+00:00 | 523.30 | 205.00 | 53.78 | 339.46 | 183.84 | 15 | No |
| 2005-01-20T07:08:00+00:00 | 511.10 | 209.48 | 63.12 | 367.28 | 143.82 | 16 | No |
| 2005-01-20T07:09:00+00:00 | 513.52 | 214.55 | 72.84 | 396.65 | 116.87 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
