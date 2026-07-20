# GLE73 · PWNK

[← Back to the GLE73 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 6.08 | 6.23 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2021-10-28T15:50:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE73 PWNK station evidence](../../../assets/gle73/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10-28T15:51:00+00:00 | 241.27 | 229.84 | 4.66 | 239.16 | 2.11 | 1 | No |
| 2021-10-28T16:01:00+00:00 | 240.58 | 230.15 | 4.54 | 239.23 | 1.35 | 1 | No |
| 2021-10-28T16:02:00+00:00 | 239.57 | 230.05 | 4.44 | 238.92 | 0.65 | 2 | No |
| 2021-10-28T16:08:00+00:00 | 245.95 | 230.57 | 4.65 | 239.87 | 6.08 | 1 | No |
| 2021-10-28T16:12:00+00:00 | 243.58 | 230.81 | 4.65 | 240.11 | 3.47 | 1 | No |
| 2021-10-28T16:17:00+00:00 | 241.64 | 231.41 | 5.09 | 241.58 | 0.06 | 1 | No |
| 2021-10-28T16:21:00+00:00 | 246.81 | 232.12 | 5.37 | 242.86 | 3.95 | 1 | No |
| 2021-10-28T16:22:00+00:00 | 244.95 | 232.30 | 5.33 | 242.96 | 1.99 | 2 | No |
| 2021-10-28T16:47:00+00:00 | 249.74 | 236.03 | 5.37 | 246.76 | 2.98 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
