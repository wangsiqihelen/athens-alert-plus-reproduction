# GLE63 · MCMU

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
| Maximum excess above threshold | 7.00 | 7.00 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-12-26T06:06:00+00:00`.

## Time-series evidence

![GLE63 MCMU station evidence](../../../assets/gle63/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-12-26T03:04:00+00:00 | 259.00 | 250.30 | 3.25 | 256.80 | 2.20 | 1 | No |
| 2001-12-26T03:52:00+00:00 | 261.57 | 250.00 | 3.52 | 257.04 | 4.53 | 1 | No |
| 2001-12-26T03:55:00+00:00 | 258.99 | 250.14 | 3.46 | 257.06 | 1.93 | 1 | No |
| 2001-12-26T06:03:00+00:00 | 260.80 | 250.40 | 3.73 | 257.85 | 2.95 | 1 | No |
| 2001-12-26T06:04:00+00:00 | 258.63 | 250.52 | 3.79 | 258.10 | 0.53 | 2 | No |
| 2001-12-26T06:06:00+00:00 | 262.76 | 250.63 | 3.80 | 258.22 | 4.54 | 1 | No |
| 2001-12-26T06:18:00+00:00 | 262.81 | 251.89 | 4.35 | 260.60 | 2.21 | 1 | No |
| 2001-12-26T06:20:00+00:00 | 263.93 | 252.01 | 4.37 | 260.75 | 3.18 | 1 | No |
| 2001-12-26T06:22:00+00:00 | 268.08 | 252.25 | 4.41 | 261.08 | 7.00 | 1 | No |
| 2001-12-26T08:52:00+00:00 | 258.95 | 251.50 | 2.60 | 256.69 | 2.26 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
