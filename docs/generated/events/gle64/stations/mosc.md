# GLE64 · MOSC

[← Back to the GLE64 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 0.64 | 0.64 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2002-08-24T01:38:00+00:00`.

## Time-series evidence

![GLE64 MOSC station evidence](../../../assets/gle64/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-08-24T00:24:00+00:00 | 208.28 | 200.29 | 3.05 | 207.91 | 0.37 | 1 | No |
| 2002-08-24T01:22:00+00:00 | 210.43 | 201.24 | 3.55 | 210.10 | 0.33 | 1 | No |
| 2002-08-24T01:49:00+00:00 | 212.92 | 202.56 | 3.89 | 212.28 | 0.64 | 1 | No |
| 2002-08-24T04:31:00+00:00 | 211.22 | 202.21 | 3.46 | 210.86 | 0.36 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
