# GLE65 · APTY

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 5 | 5 |
| First Station Alert | 2003-10-28T11:46:00+00:00 | 2003-10-28T11:46:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 4.45 | 4.45 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 APTY station evidence](../../../assets/gle65/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T08:06:00+00:00 | 155.50 | 149.92 | 2.06 | 155.07 | 0.43 | 1 | No |
| 2003-10-28T11:37:00+00:00 | 157.20 | 148.86 | 2.25 | 154.48 | 2.72 | 1 | No |
| 2003-10-28T11:38:00+00:00 | 155.90 | 148.90 | 2.26 | 154.56 | 1.34 | 2 | No |
| 2003-10-28T11:40:00+00:00 | 157.70 | 148.97 | 2.31 | 154.75 | 2.95 | 1 | No |
| 2003-10-28T11:41:00+00:00 | 156.60 | 149.00 | 2.30 | 154.75 | 1.85 | 2 | No |
| 2003-10-28T11:44:00+00:00 | 160.40 | 149.31 | 2.65 | 155.95 | 4.45 | 1 | No |
| 2003-10-28T11:45:00+00:00 | 157.00 | 149.32 | 2.67 | 155.99 | 1.01 | 2 | No |
| 2003-10-28T11:46:00+00:00 | 157.60 | 149.45 | 2.88 | 156.65 | 0.95 | 3 | Yes |
| 2003-10-28T11:47:00+00:00 | 157.20 | 149.56 | 3.02 | 157.12 | 0.08 | 4 | No |
| 2003-10-28T11:48:00+00:00 | 157.90 | 149.68 | 3.03 | 157.25 | 0.65 | 5 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
