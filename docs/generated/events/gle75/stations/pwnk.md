# GLE75 · PWNK

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.95 | 1.95 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 PWNK station evidence](../../../assets/gle75/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:08:00+00:00 | 206.77 | 198.75 | 3.74 | 206.23 | 0.54 | 1 | No |
| 2024-06-08T02:33:00+00:00 | 207.18 | 199.12 | 3.77 | 206.66 | 0.52 | 1 | No |
| 2024-06-08T02:43:00+00:00 | 207.08 | 199.68 | 3.45 | 206.57 | 0.51 | 1 | No |
| 2024-06-08T02:47:00+00:00 | 208.25 | 199.55 | 3.37 | 206.30 | 1.95 | 1 | No |
| 2024-06-08T02:48:00+00:00 | 206.78 | 199.49 | 3.38 | 206.24 | 0.54 | 2 | No |
| 2024-06-08T02:58:00+00:00 | 207.74 | 200.30 | 3.68 | 207.66 | 0.08 | 1 | No |
| 2024-06-08T03:08:00+00:00 | 208.31 | 200.45 | 3.80 | 208.05 | 0.26 | 1 | No |
| 2024-06-08T03:14:00+00:00 | 210.01 | 200.46 | 3.88 | 208.21 | 1.80 | 1 | No |
| 2024-06-08T03:56:00+00:00 | 208.11 | 200.58 | 3.60 | 207.78 | 0.33 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
