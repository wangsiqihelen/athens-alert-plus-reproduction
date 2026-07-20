# GLE74

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **TP** | **TP** |
| General Alert | 2024-05-11T02:07:00+00:00 | 2024-05-11T02:08:00+00:00 |
| Offset from reference | 17.0 min | 18.0 min |
| Available stations | 25/40 | 25/40 |
| Station-minute coverage | 60.2% | 60.2% |

## Event definition

- Official onset: `2024-05-11T01:50:00+00:00`
- Published Alert+ time: `not available`
- Evaluation window: `2024-05-11T01:35:00+00:00` to `2024-05-11T03:50:00+00:00` (inclusive)
- Catalog note: NMDB onset is preliminary; canonical Alert+ only, not Alert++.

## Evidence

![Station Alert timeline](../assets/gle74/station_alerts.png)

![Network state](../assets/gle74/network_state.png)

![Threshold evidence](../assets/gle74/threshold_evidence.png)

Selected stations: `OULU, SOPB, SOPO, THUL, LMKS`. [Compact evidence CSV](../data/gle74_evidence.csv). [See all stations](gle74/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `3`.
- Triggering stations: `OULU, SOPB, SOPO`.
- Completely unavailable stations: `ARNM, ATHN, BURE, ESOI, IRKT, KIEL, MCMU, MCRL, MGDN, MOSC, MRNY, NEU3, NRLK, NVBK, SANA`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle74_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle74_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
