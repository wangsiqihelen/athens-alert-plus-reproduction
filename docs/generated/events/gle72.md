# GLE72

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **FN** | **FN** |
| General Alert | None | None |
| Offset from reference | N/A min | N/A min |
| Available stations | 29/40 | 29/40 |
| Station-minute coverage | 71.0% | 71.1% |

## Event definition

- Official onset: `2017-09-10T16:08:00+00:00`
- Published Alert+ time: `2017-09-10T16:58:00+00:00`
- Evaluation window: `2017-09-10T15:53:00+00:00` to `2017-09-10T18:08:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle72/station_alerts.png)

![Network state](../assets/gle72/network_state.png)

![Threshold evidence](../assets/gle72/threshold_evidence.png)

Selected stations: `THUL, INVK, FSMT, APTY, KERG`. [Compact evidence CSV](../data/gle72_evidence.csv). [See all stations](gle72/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `2`.
- Triggering stations: `none`.
- Completely unavailable stations: `ARNM, BURE, ESOI, KIEL, KIEL2, MCMU, MOSC, MRNY, NRLK, NVBK, SANA`.
- The failure is retained rather than tuned away.

| Station | Max consecutive | Valid minutes | Alert starts |
|---|---:|---:|---:|
| THUL | 3 | 136 | 1 |
| INVK | 3 | 135 | 1 |
| CALM | 2 | 136 | 0 |
| NEWK | 2 | 136 | 0 |
| OULU | 2 | 136 | 0 |
| PWNK | 2 | 136 | 0 |
| SOPB | 2 | 136 | 0 |
| SOPO | 2 | 136 | 0 |

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle72_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle72_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
