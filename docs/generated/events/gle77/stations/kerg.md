# GLE77 · KERG

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:44:00+00:00 | 2025-11-11T10:44:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 9.60 | 9.60 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 KERG station evidence](../../../assets/gle77/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:49:00+00:00 | 213.09 | 191.63 | 4.75 | 203.50 | 9.60 | 8 | No |
| 2025-11-11T10:50:00+00:00 | 213.71 | 191.76 | 4.94 | 204.10 | 9.60 | 9 | No |
| 2025-11-11T10:51:00+00:00 | 207.41 | 192.13 | 5.35 | 205.50 | 1.91 | 10 | No |
| 2025-11-11T10:52:00+00:00 | 213.31 | 192.38 | 5.59 | 206.35 | 6.96 | 11 | No |
| 2025-11-11T10:53:00+00:00 | 212.09 | 192.60 | 5.77 | 207.03 | 5.06 | 12 | No |
| 2025-11-11T10:54:00+00:00 | 214.53 | 192.99 | 6.22 | 208.54 | 5.99 | 13 | No |
| 2025-11-11T10:55:00+00:00 | 215.75 | 193.42 | 6.70 | 210.15 | 5.60 | 14 | No |
| 2025-11-11T10:56:00+00:00 | 216.98 | 193.83 | 7.16 | 211.73 | 5.25 | 15 | No |
| 2025-11-11T10:57:00+00:00 | 216.37 | 194.23 | 7.24 | 212.32 | 4.04 | 16 | No |
| 2025-11-11T10:58:00+00:00 | 220.03 | 194.52 | 7.64 | 213.63 | 6.41 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
