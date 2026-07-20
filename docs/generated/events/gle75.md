# GLE75

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **FN** | **FN** |
| General Alert | None | None |
| Offset from reference | N/A min | N/A min |
| Available stations | 26/40 | 26/40 |
| Station-minute coverage | 62.6% | 62.6% |

## Event definition

- Official onset: `2024-06-08T01:58:00+00:00`
- Published Alert+ time: `not available`
- Evaluation window: `2024-06-08T01:43:00+00:00` to `2024-06-08T03:58:00+00:00` (inclusive)
- Catalog note: Weak event; NMDB onset is preliminary.

## Evidence

![Station Alert timeline](../assets/gle75/station_alerts.png)

![Network state](../assets/gle75/network_state.png)

![Threshold evidence](../assets/gle75/threshold_evidence.png)

Selected stations: `INVK, PWNK, CALM, LMKS, KERG`. [Compact evidence CSV](../data/gle75_evidence.csv). [See all stations](gle75/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `0`.
- Triggering stations: `none`.
- Completely unavailable stations: `ARNM, ATHN, BURE, ESOI, IRKT, KIEL, MCMU, MCRL, MGDN, MOSC, MRNY, NEU3, NVBK, SANA`.
- The failure is retained rather than tuned away.

| Station | Max consecutive | Valid minutes | Alert starts |
|---|---:|---:|---:|
| INVK | 2 | 136 | 0 |
| PWNK | 2 | 136 | 0 |
| APTY | 1 | 136 | 0 |
| BKSN | 1 | 136 | 0 |
| CALM | 1 | 136 | 0 |
| FSMT | 1 | 136 | 0 |
| IRK3 | 1 | 136 | 0 |
| JUNG1 | 1 | 136 | 0 |

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle75_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle75_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
