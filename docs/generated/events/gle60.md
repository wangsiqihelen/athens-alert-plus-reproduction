# GLE60

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2001-04-15T13:59:00+00:00 | 2001-04-15T13:59:00+00:00 |
| Offset from reference | 0.0 min | 0.0 min |
| Available stations | 14/40 | 14/40 |
| Station-minute coverage | 35.0% | 35.0% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2001-04-15T13:59:00+00:00`
- Evaluation window: `2001-04-15T10:00:00+00:00` to `2001-04-15T17:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle60/station_alerts.png)

![Network state](../assets/gle60/network_state.png)

![Threshold evidence](../assets/gle60/threshold_evidence.png)

Selected stations: `FSMT, MCMU, AATB, PWNK, NAIN`. [Compact evidence CSV](../data/gle60_evidence.csv). [See all stations](gle60/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `12`.
- Triggering stations: `FSMT, MCMU, AATB`.
- Completely unavailable stations: `ARNM, BKSN, BURE, CALM, INVK, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle60_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle60_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
