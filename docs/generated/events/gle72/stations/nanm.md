# GLE72 · NANM

[← Back to the GLE72 40-station overview](../../gle72.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -1.63 | -3.34 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2017-09-10T16:08:00+00:00`.
- Published Athens General Alert: `2017-09-10T16:58:00+00:00`.

## Time-series evidence

![GLE72 NANM station evidence](../../../assets/gle72/stations/nanm.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-09-10T15:57:00+00:00 | 294.74 | 288.61 | 3.45 | 298.94 | -4.20 | 0 | No |
| 2017-09-10T16:01:00+00:00 | 294.10 | 288.38 | 3.35 | 298.43 | -4.33 | 0 | No |
| 2017-09-10T16:06:00+00:00 | 294.56 | 288.10 | 3.31 | 298.04 | -3.48 | 0 | No |
| 2017-09-10T16:15:00+00:00 | 294.43 | 288.63 | 3.47 | 299.03 | -4.59 | 0 | No |
| 2017-09-10T16:41:00+00:00 | 295.18 | 289.29 | 3.36 | 299.36 | -4.17 | 0 | No |
| 2017-09-10T16:42:00+00:00 | 294.99 | 289.30 | 3.34 | 299.32 | -4.33 | 0 | No |
| 2017-09-10T16:52:00+00:00 | 298.41 | 289.93 | 3.37 | 300.04 | -1.63 | 0 | No |
| 2017-09-10T17:08:00+00:00 | 297.37 | 290.04 | 3.51 | 300.58 | -3.20 | 0 | No |
| 2017-09-10T17:22:00+00:00 | 296.42 | 290.28 | 3.55 | 300.95 | -4.52 | 0 | No |
| 2017-09-10T17:55:00+00:00 | 296.04 | 290.45 | 3.39 | 300.62 | -4.58 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
