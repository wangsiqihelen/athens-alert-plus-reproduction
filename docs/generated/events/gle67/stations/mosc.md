# GLE67 · MOSC

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.59 | 4.59 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 MOSC station evidence](../../../assets/gle67/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T14:23:00+00:00 | 186.46 | 178.94 | 2.98 | 186.39 | 0.07 | 1 | No |
| 2003-11-02T15:06:00+00:00 | 186.48 | 178.82 | 2.91 | 186.11 | 0.37 | 1 | No |
| 2003-11-02T16:28:00+00:00 | 188.52 | 180.73 | 3.09 | 188.46 | 0.06 | 1 | No |
| 2003-11-02T17:37:00+00:00 | 191.30 | 182.33 | 2.49 | 188.56 | 2.74 | 1 | No |
| 2003-11-02T17:39:00+00:00 | 193.13 | 182.32 | 2.49 | 188.54 | 4.59 | 1 | No |
| 2003-11-02T17:43:00+00:00 | 190.69 | 182.68 | 2.77 | 189.60 | 1.09 | 1 | No |
| 2003-11-02T17:47:00+00:00 | 191.16 | 183.08 | 3.14 | 190.92 | 0.24 | 1 | No |
| 2003-11-02T17:54:00+00:00 | 192.26 | 183.85 | 3.31 | 192.14 | 0.12 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
