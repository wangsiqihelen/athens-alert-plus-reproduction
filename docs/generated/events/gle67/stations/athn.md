# GLE67 · ATHN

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
| Maximum excess above threshold | 0.70 | 0.70 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 ATHN station evidence](../../../assets/gle67/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T15:56:00+00:00 | 52.48 | 49.47 | 1.17 | 52.39 | 0.10 | 1 | No |
| 2003-11-02T16:03:00+00:00 | 52.73 | 49.44 | 1.30 | 52.67 | 0.06 | 1 | No |
| 2003-11-02T16:13:00+00:00 | 53.18 | 49.49 | 1.32 | 52.79 | 0.39 | 1 | No |
| 2003-11-02T17:51:00+00:00 | 54.77 | 50.07 | 1.73 | 54.40 | 0.37 | 1 | No |
| 2003-11-02T19:32:00+00:00 | 53.40 | 49.73 | 1.38 | 53.17 | 0.23 | 1 | No |
| 2003-11-02T21:11:00+00:00 | 54.10 | 49.56 | 1.54 | 53.40 | 0.70 | 1 | No |
| 2003-11-02T21:50:00+00:00 | 53.45 | 49.32 | 1.54 | 53.18 | 0.27 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
