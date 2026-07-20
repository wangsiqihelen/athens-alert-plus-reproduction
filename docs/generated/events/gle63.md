# GLE63

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2001-12-26T06:06:00+00:00 | 2001-12-26T06:06:00+00:00 |
| Offset from reference | 0.0 min | 0.0 min |
| Available stations | 13/40 | 13/40 |
| Station-minute coverage | 32.5% | 32.5% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2001-12-26T06:06:00+00:00`
- Evaluation window: `2001-12-26T03:00:00+00:00` to `2001-12-26T10:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle63/station_alerts.png)

![Network state](../assets/gle63/network_state.png)

![Threshold evidence](../assets/gle63/threshold_evidence.png)

Selected stations: `APTY, OULU, NAIN, MCMU, FSMT`. [Compact evidence CSV](../data/gle63_evidence.csv). [See all stations](gle63/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `3`.
- Triggering stations: `APTY, OULU, NAIN`.
- Completely unavailable stations: `ARNM, BKSN, BURE, CALM, IRK2, IRK3, IRKT, JUNG, JUNG1, KERG, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, PWNK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle63_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle63_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
