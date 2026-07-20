# GLE61

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2001-04-18T02:43:00+00:00 | 2001-04-18T02:43:00+00:00 |
| Offset from reference | -1.0 min | -1.0 min |
| Available stations | 14/40 | 14/40 |
| Station-minute coverage | 35.0% | 35.0% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2001-04-18T02:44:00+00:00`
- Evaluation window: `2001-04-18T00:00:00+00:00` to `2001-04-18T06:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle61/station_alerts.png)

![Network state](../assets/gle61/network_state.png)

![Threshold evidence](../assets/gle61/threshold_evidence.png)

Selected stations: `KERG, MCMU, OULU, KIEL, MOSC`. [Compact evidence CSV](../data/gle61_evidence.csv). [See all stations](gle61/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `6`.
- Triggering stations: `KERG, MCMU, OULU`.
- Completely unavailable stations: `ARNM, BKSN, BURE, CALM, INVK, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle61_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle61_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
