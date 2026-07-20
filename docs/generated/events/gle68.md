# GLE68

> Parameter-development event; this is a reproduction check, not independent validation.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **EXPECTED_MISS** | **EXPECTED_MISS** |
| General Alert | None | None |
| Offset from reference | N/A min | N/A min |
| Available stations | 13/40 | 13/40 |
| Station-minute coverage | 32.5% | 32.5% |

## Event definition

- Official onset: `not used`
- Published Alert+ time: `not available`
- Evaluation window: `2005-01-17T06:00:00+00:00` to `2005-01-17T14:00:00+00:00` (inclusive)
- Catalog note: Published Alert Plus missed this event on an already elevated background.

## Evidence

![Station Alert timeline](../assets/gle68/station_alerts.png)

![Network state](../assets/gle68/network_state.png)

![Threshold evidence](../assets/gle68/threshold_evidence.png)

Selected stations: `PWNK, NEWK, LMKS, INVK, APTY`. [Compact evidence CSV](../data/gle68_evidence.csv). [See all stations](gle68/stations/index.md).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `0`.
- Triggering stations: `none`.
- Completely unavailable stations: `ARNM, ATHN, BKSN, BURE, CALM, IRK2, IRK3, IRKT, JUNG, JUNG1, KERG, KIEL2, MCRL, MGDN, MRNY, NANM, NEU3, NRLK, NVBK, ROME, SANA, SOPB, SOPO, TERA, THUL, TXBY, YKTK`.

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle68_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle68_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
