# GLE75 · AATB

[← Back to the GLE75 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -1.51 | -1.51 |

## Athens comparison

- Station-specific `n_sigma`: `3.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: `2024-06-08T01:58:00+00:00`.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE75 AATB station evidence](../../../assets/gle75/stations/aatb.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024-06-08T02:02:00+00:00 | 1287.00 | 1268.48 | 12.88 | 1307.12 | -20.12 | 0 | No |
| 2024-06-08T02:08:00+00:00 | 1289.00 | 1268.76 | 13.08 | 1307.99 | -18.99 | 0 | No |
| 2024-06-08T02:32:00+00:00 | 1294.40 | 1268.91 | 12.90 | 1307.60 | -13.20 | 0 | No |
| 2024-06-08T02:38:00+00:00 | 1287.10 | 1269.13 | 12.10 | 1305.42 | -18.32 | 0 | No |
| 2024-06-08T02:45:00+00:00 | 1286.50 | 1268.93 | 12.49 | 1306.40 | -19.90 | 0 | No |
| 2024-06-08T03:00:00+00:00 | 1304.50 | 1267.75 | 12.75 | 1306.01 | -1.51 | 0 | No |
| 2024-06-08T03:05:00+00:00 | 1290.80 | 1267.69 | 12.66 | 1305.66 | -14.86 | 0 | No |
| 2024-06-08T03:13:00+00:00 | 1293.70 | 1268.15 | 13.41 | 1308.38 | -14.68 | 0 | No |
| 2024-06-08T03:33:00+00:00 | 1299.00 | 1269.49 | 13.40 | 1309.71 | -10.71 | 0 | No |
| 2024-06-08T03:48:00+00:00 | 1293.60 | 1270.37 | 14.29 | 1313.25 | -19.65 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
