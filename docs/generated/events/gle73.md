# GLE73

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **TP** | **TP** |
| General Alert | 2021-10-28T16:10:00+00:00 | 2021-10-28T16:07:00+00:00 |
| Offset from reference | 20.0 min | 17.0 min |
| Available stations | 24/40 | 24/40 |
| Station-minute coverage | 59.6% | 59.6% |

## Event definition

- Official onset: `2021-10-28T15:50:00+00:00`
- Published Alert+ time: `not available`
- Evaluation window: `2021-10-28T15:35:00+00:00` to `2021-10-28T17:50:00+00:00` (inclusive)
- Catalog note: NMDB onset is preliminary; evaluated out of sample for Alert+ 2014.

## Evidence

![Station Alert timeline](../assets/gle73/station_alerts.png)

![Network state](../assets/gle73/network_state.png)

![Threshold evidence](../assets/gle73/threshold_evidence.png)

Selected stations: `SOPB, SOPO, FSMT, PWNK, THUL`. [Compact evidence CSV](../data/gle73_evidence.csv). [See all stations](gle73/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `3`.
- Triggering stations: `SOPB, SOPO, FSMT`.
- Completely unavailable stations: `ARNM, BURE, ESOI, IRK2, IRK3, IRKT, KIEL, MCMU, MCRL, MGDN, MOSC, MRNY, NANM, NEU3, NVBK, SANA`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle73_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle73_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
