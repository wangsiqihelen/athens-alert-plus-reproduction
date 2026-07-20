# GLE77 · PWNK

[← Back to the GLE77 40-station overview](../../gle77.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2025-11-11T10:27:00+00:00 | 2025-11-11T10:28:00+00:00 |
| Station Alert starts | 4 | 4 |
| Maximum excess above threshold | 33.79 | 33.96 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2025-11-11T10:10:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE77 PWNK station evidence](../../../assets/gle77/stations/pwnk.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025-11-11T10:41:00+00:00 | 231.87 | 186.60 | 8.47 | 203.54 | 28.33 | 13 | No |
| 2025-11-11T10:55:00+00:00 | 254.42 | 197.79 | 21.17 | 240.12 | 14.30 | 13 | No |
| 2025-11-11T10:56:00+00:00 | 250.24 | 198.83 | 22.04 | 242.92 | 7.32 | 14 | No |
| 2025-11-11T10:57:00+00:00 | 253.47 | 199.79 | 22.84 | 245.46 | 8.01 | 15 | No |
| 2025-11-11T10:58:00+00:00 | 254.92 | 201.05 | 23.69 | 248.43 | 6.49 | 16 | No |
| 2025-11-11T11:54:00+00:00 | 301.64 | 259.97 | 17.41 | 294.79 | 6.85 | 13 | No |
| 2025-11-11T11:55:00+00:00 | 297.40 | 260.65 | 17.74 | 296.13 | 1.27 | 14 | No |
| 2025-11-11T11:56:00+00:00 | 303.56 | 261.41 | 18.14 | 297.69 | 5.87 | 15 | No |
| 2025-11-11T11:57:00+00:00 | 302.35 | 262.13 | 18.38 | 298.88 | 3.47 | 16 | No |
| 2025-11-11T11:58:00+00:00 | 306.30 | 262.79 | 18.79 | 300.37 | 5.93 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
