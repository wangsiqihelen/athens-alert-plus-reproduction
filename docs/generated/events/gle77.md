# GLE77

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **TP** | **TP** |
| General Alert | 2025-11-11T10:15:00+00:00 | 2025-11-11T10:16:00+00:00 |
| Offset from reference | 5.0 min | 6.0 min |
| Available stations | 24/40 | 24/40 |
| Station-minute coverage | 59.9% | 60.0% |

## Event definition

- Official onset: `2025-11-11T10:10:00+00:00`
- Published Alert+ time: `not available`
- Evaluation window: `2025-11-11T09:55:00+00:00` to `2025-11-11T12:10:00+00:00` (inclusive)
- Catalog note: NMDB onset is preliminary; historical station-time validation only.

## Evidence

![Station Alert timeline](../assets/gle77/station_alerts.png)

![Network state](../assets/gle77/network_state.png)

![Threshold evidence](../assets/gle77/threshold_evidence.png)

Selected stations: `NEWK, SOPO, NAIN, SOPB, OULU`. [Compact evidence CSV](../data/gle77_evidence.csv). [See all stations](gle77/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `10`.
- Triggering stations: `NEWK, SOPO, NAIN`.
- Completely unavailable stations: `ARNM, BURE, ESOI, IRK2, IRK3, KIEL, MCMU, MCRL, MGDN, MOSC, MRNY, NANM, NEU3, NRLK, NVBK, SANA`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle77_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle77_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
