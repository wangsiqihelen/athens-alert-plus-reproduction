# GLE63 · ATHN

[← Back to the GLE63 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.28 | 1.28 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 ATHN station evidence](../../../assets/gle63/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T03:42:00+00:00 | 57.43 | 52.67 | 1.39 | 56.15 | 1.28 | 1 | No |
| 2001-12-26T04:40:00+00:00 | 56.57 | 52.63 | 1.48 | 56.33 | 0.24 | 1 | No |
| 2001-12-26T06:09:00+00:00 | 56.40 | 52.64 | 1.38 | 56.09 | 0.31 | 1 | No |
| 2001-12-26T06:36:00+00:00 | 57.17 | 52.69 | 1.37 | 56.12 | 1.05 | 1 | No |
| 2001-12-26T08:43:00+00:00 | 56.42 | 51.67 | 1.52 | 55.46 | 0.96 | 1 | No |
| 2001-12-26T09:11:00+00:00 | 56.38 | 51.72 | 1.57 | 55.64 | 0.75 | 1 | No |
| 2001-12-26T09:12:00+00:00 | 56.13 | 51.79 | 1.59 | 55.76 | 0.37 | 2 | No |
| 2001-12-26T09:22:00+00:00 | 57.20 | 52.20 | 1.68 | 56.39 | 0.81 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
