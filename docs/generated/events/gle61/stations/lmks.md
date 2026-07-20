# GLE61 · LMKS

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 5.47 | 5.47 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 LMKS station evidence](../../../assets/gle61/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T01:12:00+00:00 | 409.20 | 399.36 | 3.34 | 407.71 | 1.49 | 1 | No |
| 2001-04-18T02:35:00+00:00 | 406.87 | 392.22 | 3.67 | 401.40 | 5.47 | 1 | No |
| 2001-04-18T02:38:00+00:00 | 405.00 | 392.39 | 3.89 | 402.11 | 2.89 | 1 | No |
| 2001-04-18T02:40:00+00:00 | 405.67 | 392.65 | 4.00 | 402.65 | 3.02 | 1 | No |
| 2001-04-18T02:41:00+00:00 | 406.82 | 392.87 | 4.40 | 403.85 | 2.96 | 2 | No |
| 2001-04-18T03:15:00+00:00 | 417.48 | 399.17 | 6.24 | 414.78 | 2.71 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
