# GLE77 · LMKS

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 8 | 8 |
| First Station Alert | 2025-11-11T10:28:00+00:00 | 2025-11-11T10:28:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 11.16 | 11.16 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 LMKS station evidence](../../../assets/gle77/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:29:00+00:00 | 388.21 | 371.37 | 4.20 | 381.88 | 6.33 | 4 | No |
| 2025-11-11T10:34:00+00:00 | 393.00 | 372.28 | 5.05 | 384.90 | 8.10 | 4 | No |
| 2025-11-11T10:35:00+00:00 | 386.43 | 372.56 | 5.45 | 386.18 | 0.25 | 5 | No |
| 2025-11-11T10:36:00+00:00 | 391.96 | 372.81 | 5.51 | 386.58 | 5.38 | 6 | No |
| 2025-11-11T10:37:00+00:00 | 392.25 | 373.17 | 6.02 | 388.23 | 4.02 | 7 | No |
| 2025-11-11T10:38:00+00:00 | 389.58 | 373.37 | 6.28 | 389.09 | 0.49 | 8 | No |
| 2025-11-11T10:42:00+00:00 | 404.06 | 374.91 | 7.19 | 392.90 | 11.16 | 3 | No |
| 2025-11-11T10:49:00+00:00 | 404.67 | 377.92 | 9.56 | 401.82 | 2.85 | 4 | No |
| 2025-11-11T10:50:00+00:00 | 407.34 | 378.36 | 9.90 | 403.12 | 4.22 | 5 | No |
| 2025-11-11T10:51:00+00:00 | 405.28 | 378.85 | 9.94 | 403.70 | 1.58 | 6 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
