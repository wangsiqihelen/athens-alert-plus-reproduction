# GLE62 · PWNK

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 3 | 3 |
| First Station Alert | 2001-11-04T16:45:00+00:00 | 2001-11-04T16:45:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.29 | 7.29 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 PWNK station evidence](../../../assets/gle62/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T14:21:00+00:00 | 207.88 | 201.40 | 2.25 | 205.91 | 1.97 | 1 | No |
| 2001-11-04T14:22:00+00:00 | 206.52 | 201.42 | 2.26 | 205.95 | 0.57 | 2 | No |
| 2001-11-04T15:59:00+00:00 | 208.29 | 202.21 | 2.14 | 206.48 | 1.81 | 1 | No |
| 2001-11-04T16:44:00+00:00 | 207.76 | 201.91 | 2.59 | 207.09 | 0.67 | 2 | No |
| 2001-11-04T16:45:00+00:00 | 208.16 | 201.90 | 2.59 | 207.07 | 1.09 | 3 | Yes |
| 2001-11-04T16:48:00+00:00 | 214.39 | 201.94 | 2.58 | 207.10 | 7.29 | 1 | No |
| 2001-11-04T16:49:00+00:00 | 207.42 | 202.05 | 2.68 | 207.42 | 0.00 | 2 | No |
| 2001-11-04T18:42:00+00:00 | 213.61 | 206.52 | 2.63 | 211.77 | 1.84 | 1 | No |
| 2001-11-04T20:26:00+00:00 | 213.65 | 205.56 | 2.72 | 211.00 | 2.65 | 1 | No |
| 2001-11-04T20:27:00+00:00 | 211.42 | 205.57 | 2.72 | 211.01 | 0.41 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
