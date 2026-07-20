# GLE69

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2005-01-20T06:53:00+00:00 | 2005-01-20T06:53:00+00:00 |
| Offset from reference | 3.0 min | 3.0 min |
| Available stations | 13/40 | 13/40 |
| Station-minute coverage | 32.5% | 32.5% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2005-01-20T06:50:00+00:00`
- Evaluation window: `2005-01-20T03:00:00+00:00` to `2005-01-20T11:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle69/station_alerts.png)

![Network state](../assets/gle69/network_state.png)

![Threshold evidence](../assets/gle69/threshold_evidence.png)

Selected stations: `MCMU, NEWK, MOSC, NAIN, OULU`. [Compact evidence CSV](../data/gle69_evidence.csv). [See all stations](gle69/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `11`.
- Triggering stations: `MCMU, NEWK, MOSC`.
- Completely unavailable stations: `ARNM, ATHN, BKSN, BURE, CALM, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, PWNK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle69_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle69_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
