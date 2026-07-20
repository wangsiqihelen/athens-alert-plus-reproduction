# GLE61 · APTY

[← Back to the GLE61 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 4 | 4 |
| First Station Alert | 2001-04-18T02:46:00+00:00 | 2001-04-18T02:46:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 7.72 | 7.72 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-04-18T02:44:00+00:00`.

## Time-series evidence

![GLE61 APTY station evidence](../../../assets/gle61/stations/apty.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-04-18T02:45:00+00:00 | 166.10 | 157.38 | 2.99 | 164.85 | 1.25 | 2 | No |
| 2001-04-18T02:46:00+00:00 | 166.70 | 157.38 | 2.99 | 164.86 | 1.84 | 3 | Yes |
| 2001-04-18T02:47:00+00:00 | 166.90 | 157.44 | 3.05 | 165.05 | 1.85 | 4 | No |
| 2001-04-18T02:50:00+00:00 | 168.30 | 157.55 | 3.24 | 165.65 | 2.65 | 2 | No |
| 2001-04-18T02:58:00+00:00 | 169.70 | 158.73 | 4.38 | 169.67 | 0.03 | 2 | No |
| 2001-04-18T02:59:00+00:00 | 175.70 | 158.91 | 4.32 | 169.71 | 5.99 | 3 | No |
| 2001-04-18T03:00:00+00:00 | 173.50 | 159.04 | 4.44 | 170.14 | 3.36 | 4 | No |
| 2001-04-18T03:03:00+00:00 | 172.40 | 159.65 | 5.09 | 172.37 | 0.03 | 2 | No |
| 2001-04-18T03:04:00+00:00 | 179.70 | 159.83 | 5.25 | 172.95 | 6.75 | 3 | Yes |
| 2001-04-18T03:05:00+00:00 | 181.80 | 160.22 | 5.54 | 174.08 | 7.72 | 4 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
