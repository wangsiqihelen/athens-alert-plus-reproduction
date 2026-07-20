# GLE62 · OULU

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.86 | 2.86 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 OULU station evidence](../../../assets/gle62/stations/oulu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T13:28:00+00:00 | 105.54 | 99.11 | 1.87 | 102.85 | 2.69 | 1 | No |
| 2001-11-04T13:58:00+00:00 | 105.60 | 99.54 | 2.01 | 103.56 | 2.04 | 1 | No |
| 2001-11-04T16:24:00+00:00 | 103.11 | 99.24 | 1.91 | 103.06 | 0.05 | 2 | No |
| 2001-11-04T16:44:00+00:00 | 105.97 | 99.44 | 2.07 | 103.58 | 2.38 | 1 | No |
| 2001-11-04T16:48:00+00:00 | 106.33 | 99.33 | 2.07 | 103.47 | 2.86 | 1 | No |
| 2001-11-04T18:26:00+00:00 | 106.21 | 100.80 | 2.00 | 104.80 | 1.41 | 1 | No |
| 2001-11-04T18:56:00+00:00 | 107.26 | 100.58 | 2.13 | 104.84 | 2.41 | 1 | No |
| 2001-11-04T19:07:00+00:00 | 107.38 | 100.57 | 2.30 | 105.16 | 2.22 | 1 | No |
| 2001-11-04T19:46:00+00:00 | 106.06 | 101.21 | 2.12 | 105.46 | 0.61 | 1 | No |
| 2001-11-04T20:53:00+00:00 | 106.22 | 100.78 | 1.77 | 104.33 | 1.89 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
