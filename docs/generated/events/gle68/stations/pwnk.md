# GLE68 · PWNK

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 99.8% | 99.8% |
| Complete-baseline coverage | 87.3% | 87.3% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.65 | 2.65 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 PWNK station evidence](../../../assets/gle68/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T06:59:00+00:00 | 211.55 | 203.96 | 2.47 | 208.90 | 2.65 | 1 | No |
| 2005-01-17T07:00:00+00:00 | 209.29 | 203.94 | 2.49 | 208.91 | 0.38 | 2 | No |
| 2005-01-17T08:19:00+00:00 | 212.27 | 204.46 | 2.76 | 209.97 | 2.30 | 1 | No |
| 2005-01-17T09:01:00+00:00 | 210.12 | 204.65 | 2.47 | 209.60 | 0.52 | 1 | No |
| 2005-01-17T09:23:00+00:00 | 209.93 | 204.71 | 2.50 | 209.72 | 0.21 | 1 | No |
| 2005-01-17T09:30:00+00:00 | 209.89 | 204.58 | 2.48 | 209.55 | 0.34 | 1 | No |
| 2005-01-17T10:49:00+00:00 | 211.65 | 203.88 | 3.42 | 210.73 | 0.92 | 1 | No |
| 2005-01-17T11:01:00+00:00 | 212.47 | 204.11 | 3.40 | 210.91 | 1.56 | 1 | No |
| 2005-01-17T11:35:00+00:00 | 210.89 | 203.66 | 3.39 | 210.45 | 0.44 | 1 | No |
| 2005-01-17T13:56:00+00:00 | 205.97 | 199.35 | 3.09 | 205.53 | 0.44 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
