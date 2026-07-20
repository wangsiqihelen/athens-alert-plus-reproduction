# GLE67 · KERG

[← Back to the GLE67 40-station overview](index.md)

## Station result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Highest state | **Alert** | **Alert** |
| Measurement coverage | 100.0% | 100.0% |
| Complete-baseline coverage | 100.0% | 100.0% |
| Maximum consecutive exceedances | 6 | 6 |
| First Station Alert | 2003-11-02T17:43:00+00:00 | 2003-11-02T17:43:00+00:00 |
| Station Alert starts | 1 | 1 |
| Maximum excess above threshold | 6.60 | 6.60 |

## Athens comparison

- Station-specific `n_sigma`: `2.5`.
- Published Athens Station Alert time: `not listed for this station`.
- Official GLE onset: ``.
- Published Athens General Alert: `2003-11-02T17:42:00+00:00`.

## Time-series evidence

![GLE67 KERG station evidence](../../../assets/gle67/stations/kerg.png)

The shaded interval is the fixed 15-minute Station Alert hold. Gaps are
missing data and are not interpolated. See the [measurement and baseline-point
definitions](../../../../data.md#what-is-one-measurement-or-baseline-point).

## Most relevant historical_ori minutes

The table shows strict exceedances, or—if none occurred—the minutes closest to the threshold.

| UTC | Value | Baseline mean | Baseline std | Threshold | Excess | Run | Alert start |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2003-11-02T17:38:00+00:00 | 183.47 | 176.54 | 2.68 | 183.25 | 0.22 | 2 | No |
| 2003-11-02T17:42:00+00:00 | 186.16 | 176.91 | 2.70 | 183.66 | 2.50 | 2 | No |
| 2003-11-02T17:43:00+00:00 | 190.87 | 177.06 | 2.88 | 184.27 | 6.60 | 3 | Yes |
| 2003-11-02T17:44:00+00:00 | 190.01 | 177.19 | 2.99 | 184.67 | 5.33 | 4 | No |
| 2003-11-02T17:47:00+00:00 | 190.87 | 177.58 | 3.26 | 185.73 | 5.14 | 2 | No |
| 2003-11-02T17:48:00+00:00 | 192.88 | 177.75 | 3.43 | 186.34 | 6.55 | 3 | No |
| 2003-11-02T17:49:00+00:00 | 191.54 | 178.00 | 3.82 | 187.55 | 3.99 | 4 | No |
| 2003-11-02T17:50:00+00:00 | 190.87 | 178.25 | 4.10 | 188.51 | 2.36 | 5 | No |
| 2003-11-02T17:51:00+00:00 | 189.52 | 178.42 | 4.09 | 188.65 | 0.87 | 6 | No |
| 2003-11-02T17:54:00+00:00 | 191.54 | 179.17 | 4.95 | 191.53 | 0.01 | 2 | No |

## Interpretation

- `Unavailable` means no valid current measurement in this evaluation window.
- `Quiet`, `Watch`, `Warning`, and `Alert` correspond to maximum runs of 0, 1, 2, and at least 3 consecutive strict exceedances.
- The chart is derived from the canonical station-time calculation; it does not represent Athens server or arrival timing.
- Full NMDB source archives are not redistributed on this website.
