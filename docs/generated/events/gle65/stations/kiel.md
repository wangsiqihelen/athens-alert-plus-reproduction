# GLE65 · KIEL

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 8 | 8 |
| First Station Alert | 2003-10-28T11:23:00+00:00 | 2003-10-28T11:23:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 7.56 | 7.56 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 KIEL station evidence](../../../assets/gle65/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T09:22:00+00:00 | 159.23 | 150.18 | 2.68 | 156.88 | 2.35 | 1 | No |
| 2003-10-28T11:21:00+00:00 | 159.23 | 147.64 | 3.05 | 155.26 | 3.98 | 1 | No |
| 2003-10-28T11:22:00+00:00 | 162.83 | 147.64 | 3.05 | 155.27 | 7.56 | 2 | No |
| 2003-10-28T11:23:00+00:00 | 160.05 | 147.72 | 3.05 | 155.35 | 4.70 | 3 | Yes |
| 2003-10-28T11:24:00+00:00 | 159.15 | 147.72 | 3.06 | 155.37 | 3.78 | 4 | No |
| 2003-10-28T11:25:00+00:00 | 161.17 | 147.69 | 3.05 | 155.31 | 5.86 | 5 | No |
| 2003-10-28T11:26:00+00:00 | 160.70 | 147.72 | 3.07 | 155.38 | 5.32 | 6 | No |
| 2003-10-28T11:27:00+00:00 | 161.62 | 147.90 | 3.41 | 156.41 | 5.20 | 7 | No |
| 2003-10-28T11:28:00+00:00 | 161.23 | 148.09 | 3.89 | 157.80 | 3.43 | 8 | No |
| 2003-10-28T14:14:00+00:00 | 161.63 | 152.25 | 2.54 | 158.61 | 3.02 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
