# GLE65 · MOSC

[← Back to the GLE65 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Quiet** | **Quiet** |
| Measurement coverage | 97.6% | 97.6% |
| Complete-baseline coverage | 66.3% | 66.3% |
| Maximum consecutive exceedances | 0 | 0 |
| First Station Alert | None | None |
| Station Alert starts | 0 | 0 |
| Maximum excess above threshold | -1.13 | -1.13 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-10-28T11:17:00+00:00`.

## Time-series evidence

![GLE65 MOSC station evidence](../../../assets/gle65/stations/mosc.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-10-28T09:23:00+00:00 | 205.54 | 200.51 | 2.86 | 207.67 | -2.13 | 0 | No |
| 2003-10-28T10:05:00+00:00 | 205.19 | 199.42 | 2.76 | 206.32 | -1.13 | 0 | No |
| 2003-10-28T12:41:00+00:00 | 208.28 | 204.19 | 2.90 | 211.43 | -3.15 | 0 | No |
| 2003-10-28T13:12:00+00:00 | 208.35 | 203.40 | 3.26 | 211.56 | -3.21 | 0 | No |
| 2003-10-28T13:35:00+00:00 | 208.66 | 203.24 | 2.99 | 210.72 | -2.06 | 0 | No |
| 2003-10-28T14:29:00+00:00 | 207.20 | 202.94 | 3.00 | 210.45 | -3.25 | 0 | No |
| 2003-10-28T14:31:00+00:00 | 208.56 | 202.98 | 2.98 | 210.43 | -1.87 | 0 | No |
| 2003-10-28T14:33:00+00:00 | 207.25 | 202.94 | 2.99 | 210.40 | -3.15 | 0 | No |
| 2003-10-28T14:47:00+00:00 | 207.70 | 203.25 | 2.88 | 210.46 | -2.76 | 0 | No |
| 2003-10-28T14:57:00+00:00 | 207.46 | 203.20 | 2.90 | 210.45 | -2.99 | 0 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
