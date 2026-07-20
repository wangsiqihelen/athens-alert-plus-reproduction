# GLE61 · KERG

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 82.0% | 82.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2001-04-18T02:39:00+00:00 | 2001-04-18T02:39:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6.39 | 6.39 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 KERG station evidence](../../../assets/gle61/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T02:44:00+00:00 | 200.60 | 192.14 | 2.68 | 198.85 | 1.76 | 8 | No |
| 2001-04-18T02:45:00+00:00 | 200.01 | 192.25 | 2.87 | 199.43 | 0.58 | 9 | No |
| 2001-04-18T02:46:00+00:00 | 206.91 | 192.45 | 3.23 | 200.54 | 6.37 | 10 | No |
| 2001-04-18T02:47:00+00:00 | 203.36 | 192.59 | 3.52 | 201.40 | 1.96 | 11 | No |
| 2001-04-18T02:48:00+00:00 | 206.71 | 192.73 | 3.62 | 201.80 | 4.91 | 12 | No |
| 2001-04-18T02:49:00+00:00 | 204.93 | 192.82 | 3.77 | 202.24 | 2.70 | 13 | No |
| 2001-04-18T02:50:00+00:00 | 209.07 | 193.00 | 3.88 | 202.70 | 6.37 | 14 | No |
| 2001-04-18T02:51:00+00:00 | 204.34 | 193.09 | 3.98 | 203.04 | 1.30 | 15 | No |
| 2001-04-18T02:52:00+00:00 | 210.62 | 193.32 | 4.36 | 204.23 | 6.39 | 16 | No |
| 2001-04-18T02:53:00+00:00 | 208.85 | 193.53 | 4.54 | 204.88 | 3.97 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
