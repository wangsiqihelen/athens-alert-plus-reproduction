# GLE77 · NAIN

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 97.8% | 100.0% |
| Complete-baseline coverage | 58.1% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:15:00+00:00 | 2025-11-11T10:16:00+00:00 |
| Station Alert starts | 2 | 2 |
| Maximum excess above threshold | 7064.35 | 100.70 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 NAIN station evidence](../../../assets/gle77/stations/nain.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:23:00+00:00 | 299.42 | 180.57 | 8.26 | 201.22 | 98.20 | 11 | No |
| 2025-11-11T10:24:00+00:00 | 306.63 | 181.55 | 10.71 | 208.33 | 98.30 | 12 | No |
| 2025-11-11T10:25:00+00:00 | 316.67 | 182.69 | 13.54 | 216.53 | 100.14 | 13 | No |
| 2025-11-11T10:26:00+00:00 | 322.19 | 184.02 | 16.70 | 225.78 | 96.41 | 14 | No |
| 2025-11-11T10:27:00+00:00 | 324.02 | 185.56 | 20.25 | 236.18 | 87.84 | 15 | No |
| 2025-11-11T10:28:00+00:00 | 332.19 | 187.30 | 23.92 | 247.10 | 85.09 | 16 | No |
| 2025-11-11T10:29:00+00:00 | 338.02 | 189.28 | 27.94 | 259.12 | 78.90 | 17 | No |
| 2025-11-11T10:42:00+00:00 | 432.41 | 226.35 | 72.38 | 407.29 | 25.12 | 12 | No |
| 2025-11-11T10:43:00+00:00 | 423.77 | 229.97 | 75.25 | 418.10 | 5.67 | 13 | No |
| 2025-11-11T10:44:00+00:00 | 437.51 | 233.72 | 78.14 | 429.07 | 8.44 | 14 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
