# GLE65 · ATHN

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 0.85 | 0.85 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 ATHN station evidence](../../../assets/gle65/stations/athn.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T09:36:00+00:00 | 56.22 | 51.74 | 1.64 | 55.83 | 0.39 | 1 | No |
| 2003-10-28T10:34:00+00:00 | 56.72 | 51.74 | 1.65 | 55.86 | 0.85 | 1 | No |
| 2003-10-28T12:16:00+00:00 | 56.07 | 51.11 | 1.78 | 55.57 | 0.50 | 1 | No |
| 2003-10-28T13:57:00+00:00 | 55.50 | 51.24 | 1.65 | 55.37 | 0.13 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
