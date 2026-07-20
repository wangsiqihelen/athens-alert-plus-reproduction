# GLE61 · PWNK

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 7 | 7 |
| First Station Alert | 2001-04-18T03:43:00+00:00 | 2001-04-18T03:43:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 9.37 | 9.37 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 PWNK station evidence](../../../assets/gle61/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T02:49:00+00:00 | 203.16 | 195.58 | 3.30 | 202.18 | 0.98 | 2 | No |
| 2001-04-18T03:42:00+00:00 | 209.14 | 201.35 | 3.56 | 208.47 | 0.67 | 2 | No |
| 2001-04-18T03:43:00+00:00 | 210.05 | 201.47 | 3.51 | 208.48 | 1.57 | 3 | Yes |
| 2001-04-18T03:44:00+00:00 | 217.82 | 201.60 | 3.43 | 208.45 | 9.37 | 4 | No |
| 2001-04-18T03:45:00+00:00 | 214.64 | 201.83 | 3.26 | 208.35 | 6.29 | 5 | No |
| 2001-04-18T03:46:00+00:00 | 212.47 | 202.02 | 3.29 | 208.59 | 3.88 | 6 | No |
| 2001-04-18T03:47:00+00:00 | 212.96 | 202.19 | 3.52 | 209.24 | 3.72 | 7 | No |
| 2001-04-18T03:50:00+00:00 | 212.25 | 202.91 | 4.08 | 211.08 | 1.17 | 2 | No |
| 2001-04-18T03:51:00+00:00 | 219.61 | 203.24 | 4.22 | 211.69 | 7.92 | 3 | No |
| 2001-04-18T03:52:00+00:00 | 215.59 | 203.45 | 4.37 | 212.18 | 3.41 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
