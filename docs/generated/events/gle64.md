# GLE64

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2002-08-24T01:35:00+00:00 | 2002-08-24T01:35:00+00:00 |
| Offset from reference | -3.0 min | -3.0 min |
| Available stations | 15/40 | 15/40 |
| Station-minute coverage | 37.1% | 37.1% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2002-08-24T01:38:00+00:00`
- Evaluation window: `2002-08-23T23:00:00+00:00` to `2002-08-24T05:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle64/station_alerts.png)

![Network state](../assets/gle64/network_state.png)

![Threshold evidence](../assets/gle64/threshold_evidence.png)

Selected stations: `APTY, FSMT, MCMU, INVK, PWNK`. [Compact evidence CSV](../data/gle64_evidence.csv). [See all stations](gle64/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `5`.
- Triggering stations: `APTY, FSMT, MCMU`.
- Completely unavailable stations: `ARNM, BKSN, BURE, CALM, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle64_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle64_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
