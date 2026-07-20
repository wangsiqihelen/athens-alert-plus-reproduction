# GLE59

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2000-07-14T10:37:00+00:00 | 2000-07-14T10:37:00+00:00 |
| Offset from reference | 0.0 min | 0.0 min |
| Available stations | 7/40 | 7/40 |
| Station-minute coverage | 16.3% | 16.3% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2000-07-14T10:37:00+00:00`
- Evaluation window: `2000-07-14T07:00:00+00:00` to `2000-07-14T14:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle59/station_alerts.png)

![Network state](../assets/gle59/network_state.png)

![Threshold evidence](../assets/gle59/threshold_evidence.png)

Selected stations: `APTY, OULU, KERG, KIEL, MCMU`. [Compact evidence CSV](../data/gle59_evidence.csv). [See all stations](gle59/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `6`.
- Triggering stations: `APTY, OULU, KERG`.
- Completely unavailable stations: `AATB, ARNM, ATHN, BKSN, BURE, CALM, FSMT, INVK, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, LMKS, MCRL, MGDN, MRNY, NAIN, NANM, NEU3, NEWK, NRLK, NVBK, PWNK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle59_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle59_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
