# GLE62 · LMKS

[← Back to the GLE62 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Watch** | **Watch** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 1 | 1 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | 4.37 | 4.37 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2001-11-04T16:58:00+00:00`.

## Time-series evidence

![GLE62 LMKS station evidence](../../../assets/gle62/stations/lmks.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001-11-04T14:10:00+00:00 | 424.00 | 413.05 | 4.23 | 423.62 | 0.38 | 1 | No |
| 2001-11-04T14:31:00+00:00 | 423.05 | 413.91 | 3.62 | 422.96 | 0.09 | 1 | No |
| 2001-11-04T14:53:00+00:00 | 425.58 | 415.35 | 3.58 | 424.29 | 1.29 | 1 | No |
| 2001-11-04T16:47:00+00:00 | 427.97 | 413.68 | 3.97 | 423.60 | 4.37 | 1 | No |
| 2001-11-04T16:52:00+00:00 | 424.40 | 413.95 | 4.00 | 423.96 | 0.44 | 1 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
