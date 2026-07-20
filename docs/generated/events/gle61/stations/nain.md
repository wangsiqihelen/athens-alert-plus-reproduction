# GLE61 · NAIN

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2001-04-18T02:59:00+00:00 | 2001-04-18T02:59:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.46 | 7.46 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 NAIN station evidence](../../../assets/gle61/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T00:21:00+00:00 | 204.18 | 192.11 | 4.25 | 202.73 | 1.45 | 1 | No |
| 2001-04-18T02:47:00+00:00 | 206.05 | 191.59 | 4.71 | 203.36 | 2.69 | 1 | No |
| 2001-04-18T02:48:00+00:00 | 206.20 | 191.67 | 4.81 | 203.68 | 2.52 | 2 | No |
| 2001-04-18T02:55:00+00:00 | 209.36 | 192.58 | 5.42 | 206.14 | 3.22 | 1 | No |
| 2001-04-18T02:57:00+00:00 | 209.26 | 192.70 | 5.49 | 206.42 | 2.84 | 1 | No |
| 2001-04-18T02:58:00+00:00 | 213.95 | 192.75 | 5.49 | 206.49 | 7.46 | 2 | No |
| 2001-04-18T02:59:00+00:00 | 209.88 | 192.98 | 5.62 | 207.02 | 2.86 | 3 | Yes |
| 2001-04-18T03:00:00+00:00 | 212.98 | 193.09 | 5.80 | 207.60 | 5.38 | 4 | No |
| 2001-04-18T03:03:00+00:00 | 213.60 | 193.93 | 6.61 | 210.45 | 3.15 | 1 | No |
| 2001-04-18T03:24:00+00:00 | 228.78 | 200.69 | 9.88 | 225.40 | 3.38 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
