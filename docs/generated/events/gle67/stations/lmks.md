# GLE67 · LMKS

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Warning** | **Warning** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 2 | 2 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 2.96 | 2.96 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 LMKS station evidence](../../../assets/gle67/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T14:26:00+00:00 | 357.37 | 349.45 | 2.98 | 356.90 | 0.46 | 1 | No |
| 2003-11-02T14:30:00+00:00 | 358.50 | 349.60 | 3.22 | 357.65 | 0.85 | 1 | No |
| 2003-11-02T15:58:00+00:00 | 362.67 | 352.00 | 3.95 | 361.88 | 0.78 | 1 | No |
| 2003-11-02T15:59:00+00:00 | 365.07 | 352.18 | 3.97 | 362.11 | 2.96 | 2 | No |
| 2003-11-02T16:15:00+00:00 | 364.40 | 353.66 | 4.05 | 363.80 | 0.60 | 1 | No |
| 2003-11-02T17:02:00+00:00 | 369.50 | 357.35 | 4.64 | 368.94 | 0.56 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
