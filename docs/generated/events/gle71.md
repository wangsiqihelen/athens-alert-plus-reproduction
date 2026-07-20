# GLE71

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **REPRODUCED** | **REPRODUCED** |
| General Alert | 2012-05-17T01:58:00+00:00 | 2012-05-17T01:59:00+00:00 |
| Offset from reference | -2.0 min | -1.0 min |
| Available stations | 34/40 | 34/40 |
| Station-minute coverage | 83.0% | 83.1% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `2012-05-17T02:00:00+00:00`
- Evaluation window: `2012-05-16T23:00:00+00:00` to `2012-05-17T06:00:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle71/station_alerts.png)

![Network state](../assets/gle71/network_state.png)

![Threshold evidence](../assets/gle71/threshold_evidence.png)

Selected stations: `MRNY, APTY, SOPB, OULU, SOPO`. [Compact evidence CSV](../data/gle71_evidence.csv). [See all stations](gle71/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `7`.
- Triggering stations: `MRNY, APTY, SOPB`.
- Completely unavailable stations: `ARNM, BURE, CALM, NEU3, NVBK, SANA`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle71_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle71_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
