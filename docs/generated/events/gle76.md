# GLE76

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **FN** | **FN** |
| General Alert | None | None |
| Offset from reference | N/A min | N/A min |
| Available stations | 24/40 | 24/40 |
| Station-minute coverage | 60.0% | 60.0% |

## Event definition

- Official onset: `2024-11-21T18:10:00+00:00`
- Published Alert+ time: `not available`
- Evaluation window: `2024-11-21T17:55:00+00:00` to `2024-11-21T20:10:00+00:00` (inclusive)
- Catalog note: NMDB onset is preliminary.

## Evidence

![Station Alert timeline](../assets/gle76/station_alerts.png)

![Network state](../assets/gle76/network_state.png)

![Threshold evidence](../assets/gle76/threshold_evidence.png)

Selected stations: `INVK, THUL, SOPB, KERG, YKTK`. [Compact evidence CSV](../data/gle76_evidence.csv). [See all stations](gle76/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `0`.
- Triggering stations: `none`.
- Completely unavailable stations: `ARNM, BURE, ESOI, IRK2, IRK3, IRKT, KIEL, MCMU, MCRL, MGDN, MOSC, MRNY, NANM, NEU3, NVBK, SANA`.
- The failure is retained rather than tuned away.

| Station | Max consecutive | Valid minutes | Alert starts |
|---|---:|---:|---:|
| INVK | 2 | 136 | 0 |
| KERG | 2 | 136 | 0 |
| SOPB | 2 | 136 | 0 |
| THUL | 2 | 136 | 0 |
| APTY | 1 | 136 | 0 |
| CALM | 1 | 136 | 0 |
| FSMT | 1 | 136 | 0 |
| JUNG1 | 1 | 136 | 0 |

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle76_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle76_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
