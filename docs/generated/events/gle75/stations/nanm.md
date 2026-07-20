# GLE75 · NANM

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -0.28 | -0.28 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 NANM station evidence](../../../assets/gle75/stations/nanm.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T01:46:00+00:00 | 264.76 | 258.09 | 3.35 | 268.13 | -3.36 | 0 | No |
| 2024-06-08T02:32:00+00:00 | 262.66 | 256.83 | 3.39 | 267.00 | -4.34 | 0 | No |
| 2024-06-08T02:53:00+00:00 | 263.59 | 256.34 | 3.26 | 266.12 | -2.53 | 0 | No |
| 2024-06-08T02:54:00+00:00 | 262.59 | 256.32 | 3.24 | 266.04 | -3.45 | 0 | No |
| 2024-06-08T03:12:00+00:00 | 262.40 | 256.78 | 3.04 | 265.91 | -3.52 | 0 | No |
| 2024-06-08T03:13:00+00:00 | 265.69 | 256.72 | 3.08 | 265.97 | -0.28 | 0 | No |
| 2024-06-08T03:18:00+00:00 | 261.98 | 256.80 | 3.18 | 266.32 | -4.35 | 0 | No |
| 2024-06-08T03:41:00+00:00 | 261.61 | 257.23 | 3.22 | 266.88 | -5.27 | 0 | No |
| 2024-06-08T03:47:00+00:00 | 263.61 | 257.48 | 3.25 | 267.23 | -3.62 | 0 | No |
| 2024-06-08T03:55:00+00:00 | 264.26 | 257.58 | 3.28 | 267.43 | -3.17 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
