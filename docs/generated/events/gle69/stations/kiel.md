# GLE69 · KIEL

[← Back to the GLE69 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 17 | 17 |
| First Station Alert | 2005-01-20T06:54:00+00:00 | 2005-01-20T06:54:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 101.84 | 101.84 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2005-01-20T06:50:00+00:00`.

## Time-series evidence

![GLE69 KIEL station evidence](../../../assets/gle69/stations/kiel.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-20T06:59:00+00:00 | 238.77 | 148.63 | 4.99 | 161.11 | 77.66 | 8 | No |
| 2005-01-20T07:00:00+00:00 | 258.17 | 149.54 | 8.45 | 170.67 | 87.50 | 9 | No |
| 2005-01-20T07:01:00+00:00 | 272.22 | 150.65 | 11.80 | 180.15 | 92.07 | 10 | No |
| 2005-01-20T07:02:00+00:00 | 290.25 | 151.82 | 14.64 | 188.41 | 101.84 | 11 | No |
| 2005-01-20T07:03:00+00:00 | 292.03 | 153.03 | 17.42 | 196.59 | 95.44 | 12 | No |
| 2005-01-20T07:04:00+00:00 | 297.83 | 154.22 | 19.80 | 203.73 | 94.10 | 13 | No |
| 2005-01-20T07:05:00+00:00 | 300.63 | 155.74 | 22.59 | 212.21 | 88.42 | 14 | No |
| 2005-01-20T07:06:00+00:00 | 287.90 | 157.64 | 26.12 | 222.93 | 64.97 | 15 | No |
| 2005-01-20T07:07:00+00:00 | 297.57 | 159.78 | 29.95 | 234.64 | 62.92 | 16 | No |
| 2005-01-20T07:08:00+00:00 | 280.77 | 162.17 | 34.30 | 247.92 | 32.84 | 17 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
