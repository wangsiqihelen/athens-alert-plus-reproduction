# GLE68 · FSMT

[← Back to the GLE68 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 1.72 | 1.72 |

## Athens comparison

- Station-specific `n_sigma`: `2.0`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `not available`.

## Time-series evidence

![GLE68 FSMT station evidence](../../../assets/gle68/stations/fsmt.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2005-01-17T06:08:00+00:00 | 207.54 | 201.49 | 2.70 | 206.90 | 0.64 | 1 | No |
| 2005-01-17T06:16:00+00:00 | 208.82 | 201.75 | 2.76 | 207.28 | 1.54 | 1 | No |
| 2005-01-17T07:37:00+00:00 | 208.28 | 202.65 | 2.28 | 207.20 | 1.08 | 1 | No |
| 2005-01-17T07:45:00+00:00 | 208.15 | 202.65 | 2.39 | 207.43 | 0.72 | 1 | No |
| 2005-01-17T07:50:00+00:00 | 208.42 | 202.64 | 2.38 | 207.41 | 1.01 | 1 | No |
| 2005-01-17T08:48:00+00:00 | 208.51 | 202.10 | 2.70 | 207.51 | 1.00 | 1 | No |
| 2005-01-17T08:56:00+00:00 | 208.79 | 201.76 | 2.66 | 207.07 | 1.72 | 1 | No |
| 2005-01-17T09:11:00+00:00 | 208.99 | 202.35 | 2.80 | 207.95 | 1.04 | 1 | No |
| 2005-01-17T10:43:00+00:00 | 207.75 | 202.03 | 2.45 | 206.92 | 0.83 | 1 | No |
| 2005-01-17T11:03:00+00:00 | 207.81 | 203.03 | 2.02 | 207.07 | 0.74 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
