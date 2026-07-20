# GLE70

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2006-12-13T02:53:00+00:00 | 2006-12-13T02:53:00+00:00 |
| Offset from reference | 0.0 min | 0.0 min |
| Available stations | 15/40 | 15/40 |
| Station-minute coverage | 37.5% | 37.5% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2006-12-13T02:53:00+00:00`
- Evaluation window: `2006-12-13T00:00:00+00:00` to `2006-12-13T07:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle70/station_alerts.png)

![Network state](../assets/gle70/network_state.png)

![Threshold evidence](../assets/gle70/threshold_evidence.png)

Selected stations: `KERG, KIEL, MOSC, OULU, APTY`. [Compact evidence CSV](../data/gle70_evidence.csv). [See all stations](gle70/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `12`.
- Triggering stations: `KERG, KIEL, MOSC`.
- Completely unavailable stations: `ARNM, BKSN, BURE, CALM, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle70_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle70_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
