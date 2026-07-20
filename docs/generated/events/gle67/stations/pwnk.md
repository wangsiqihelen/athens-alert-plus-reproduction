# GLE67 · PWNK

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2003-11-02T17:41:00+00:00 | 2003-11-02T17:41:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.66 | 7.66 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 PWNK station evidence](../../../assets/gle67/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T17:46:00+00:00 | 179.96 | 169.49 | 2.60 | 174.69 | 5.27 | 8 | No |
| 2003-11-02T17:47:00+00:00 | 180.34 | 169.60 | 2.74 | 175.09 | 5.25 | 9 | No |
| 2003-11-02T17:48:00+00:00 | 177.35 | 169.71 | 2.89 | 175.48 | 1.87 | 10 | No |
| 2003-11-02T17:49:00+00:00 | 176.54 | 170.01 | 3.14 | 176.30 | 0.24 | 11 | No |
| 2003-11-02T17:50:00+00:00 | 180.80 | 170.20 | 3.38 | 176.97 | 3.83 | 12 | No |
| 2003-11-02T17:51:00+00:00 | 179.46 | 170.40 | 3.58 | 177.55 | 1.91 | 13 | No |
| 2003-11-02T17:52:00+00:00 | 179.74 | 170.57 | 3.78 | 178.13 | 1.61 | 14 | No |
| 2003-11-02T17:53:00+00:00 | 182.21 | 170.81 | 3.94 | 178.69 | 3.52 | 15 | No |
| 2003-11-02T17:54:00+00:00 | 180.64 | 170.98 | 4.00 | 178.98 | 1.66 | 16 | No |
| 2003-11-02T17:55:00+00:00 | 179.57 | 171.14 | 4.03 | 179.19 | 0.38 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
