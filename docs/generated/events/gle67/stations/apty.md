# GLE67 · APTY

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2003-11-02T17:51:00+00:00 | 2003-11-02T17:51:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 2.35 | 2.35 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 APTY station evidence](../../../assets/gle67/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T16:17:00+00:00 | 143.20 | 138.34 | 1.85 | 142.96 | 0.24 | 1 | No |
| 2003-11-02T17:45:00+00:00 | 145.70 | 138.30 | 2.34 | 144.14 | 1.56 | 1 | No |
| 2003-11-02T17:49:00+00:00 | 145.10 | 138.51 | 2.50 | 144.77 | 0.33 | 1 | No |
| 2003-11-02T17:50:00+00:00 | 145.80 | 138.60 | 2.53 | 144.93 | 0.87 | 2 | No |
| 2003-11-02T17:51:00+00:00 | 147.80 | 138.74 | 2.68 | 145.45 | 2.35 | 3 | Yes |
| 2003-11-02T17:52:00+00:00 | 146.20 | 138.79 | 2.68 | 145.50 | 0.70 | 4 | No |
| 2003-11-02T17:55:00+00:00 | 147.90 | 138.94 | 2.86 | 146.11 | 1.79 | 1 | No |
| 2003-11-02T17:57:00+00:00 | 149.00 | 139.18 | 3.19 | 147.16 | 1.84 | 1 | No |
| 2003-11-02T21:45:00+00:00 | 147.90 | 141.97 | 2.14 | 147.33 | 0.57 | 1 | No |
| 2003-11-02T21:46:00+00:00 | 148.00 | 141.97 | 2.15 | 147.34 | 0.66 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
