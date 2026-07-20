# GLE65

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2003-10-28T11:22:00+00:00 | 2003-10-28T11:22:00+00:00 |
| Offset from reference | 5.0 min | 5.0 min |
| Available stations | 15/40 | 15/40 |
| Station-minute coverage | 37.4% | 37.4% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2003-10-28T11:17:00+00:00`
- Evaluation window: `2003-10-28T08:00:00+00:00` to `2003-10-28T15:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle65/station_alerts.png)

![Network state](../assets/gle65/network_state.png)

![Threshold evidence](../assets/gle65/threshold_evidence.png)

Selected stations: `LMKS, KERG, MCMU, KIEL, FSMT`. [Compact evidence CSV](../data/gle65_evidence.csv). [See all stations](gle65/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `6`.
- Triggering stations: `LMKS, KERG, MCMU`.
- Completely unavailable stations: `ARNM, BKSN, BURE, CALM, IRK2, IRK3, IRKT, JUNG, JUNG1, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle65_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle65_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
