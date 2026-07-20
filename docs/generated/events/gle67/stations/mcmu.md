# GLE67 · MCMU

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2003-11-02T17:34:00+00:00 | 2003-11-02T17:34:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 21.40 | 21.40 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 MCMU station evidence](../../../assets/gle67/stations/mcmu.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T17:39:00+00:00 | 237.63 | 216.30 | 3.64 | 223.58 | 14.05 | 8 | No |
| 2003-11-02T17:40:00+00:00 | 246.02 | 216.50 | 4.06 | 224.62 | 21.40 | 9 | No |
| 2003-11-02T17:41:00+00:00 | 242.72 | 216.82 | 4.71 | 226.24 | 16.48 | 10 | No |
| 2003-11-02T17:42:00+00:00 | 242.28 | 217.05 | 5.12 | 227.30 | 14.98 | 11 | No |
| 2003-11-02T17:43:00+00:00 | 244.52 | 217.28 | 5.45 | 228.17 | 16.35 | 12 | No |
| 2003-11-02T17:44:00+00:00 | 240.41 | 217.65 | 6.26 | 230.17 | 10.24 | 13 | No |
| 2003-11-02T17:45:00+00:00 | 247.32 | 218.02 | 6.76 | 231.54 | 15.78 | 14 | No |
| 2003-11-02T17:46:00+00:00 | 245.55 | 218.51 | 7.66 | 233.83 | 11.72 | 15 | No |
| 2003-11-02T17:47:00+00:00 | 250.54 | 219.02 | 8.23 | 235.47 | 15.07 | 16 | No |
| 2003-11-02T17:48:00+00:00 | 248.98 | 219.54 | 8.68 | 236.91 | 12.07 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
