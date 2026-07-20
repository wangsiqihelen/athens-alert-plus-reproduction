# GLE67 · FSMT

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2003-11-02T17:39:00+00:00 | 2003-11-02T17:39:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 11.66 | 11.66 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 FSMT station evidence](../../../assets/gle67/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T17:44:00+00:00 | 189.37 | 171.14 | 3.29 | 177.71 | 11.66 | 8 | No |
| 2003-11-02T17:45:00+00:00 | 186.11 | 171.29 | 3.39 | 178.08 | 8.03 | 9 | No |
| 2003-11-02T17:46:00+00:00 | 188.12 | 171.52 | 3.81 | 179.14 | 8.98 | 10 | No |
| 2003-11-02T17:47:00+00:00 | 188.26 | 171.63 | 3.91 | 179.44 | 8.82 | 11 | No |
| 2003-11-02T17:48:00+00:00 | 189.28 | 171.90 | 4.36 | 180.63 | 8.65 | 12 | No |
| 2003-11-02T17:49:00+00:00 | 187.41 | 172.14 | 4.72 | 181.58 | 5.83 | 13 | No |
| 2003-11-02T17:50:00+00:00 | 186.05 | 172.45 | 5.21 | 182.88 | 3.17 | 14 | No |
| 2003-11-02T17:51:00+00:00 | 190.62 | 172.71 | 5.50 | 183.70 | 6.92 | 15 | No |
| 2003-11-02T17:52:00+00:00 | 192.42 | 173.06 | 5.79 | 184.65 | 7.77 | 16 | No |
| 2003-11-02T17:53:00+00:00 | 190.85 | 173.32 | 6.12 | 185.55 | 5.30 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
