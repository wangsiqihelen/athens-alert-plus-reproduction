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

Selected stations: `NEWK, SOPO, NAIN, SOPB, OULU`. [Compact evidence CSV](../data/gle77_evidence.csv).

## All 40 neutron-monitor stations

`historical_ori` is the primary result. Open a station to inspect its
measurement, baseline mean, threshold, exceedances, Alert hold and the
`offline_revori` sensitivity comparison.

| Station | Athens Station Alert | n_sigma | ori state | ori max run | ori first Alert | revori state |
|---|---:|---:|---:|---:|---:|---:|
| [AATB](gle77/stations/aatb.md) | — | 3.0 | **Watch** | 1 | — | Watch |
| [APTY](gle77/stations/apty.md) | — | 2.5 | **Alert** | 15 | 10:18 | Alert |
| [ARNM](gle77/stations/arnm.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [ATHN](gle77/stations/athn.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [BKSN](gle77/stations/bksn.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [BURE](gle77/stations/bure.md) | — | 2.0 | **Unavailable** | 0 | — | Unavailable |
| [CALM](gle77/stations/calm.md) | — | 2.0 | **Warning** | 2 | — | Warning |
| [ESOI](gle77/stations/esoi.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [FSMT](gle77/stations/fsmt.md) | — | 2.0 | **Alert** | 15 | 10:45 | Alert |
| [INVK](gle77/stations/invk.md) | — | 2.0 | **Alert** | 12 | 10:45 | Alert |
| [IRK2](gle77/stations/irk2.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [IRK3](gle77/stations/irk3.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [IRKT](gle77/stations/irkt.md) | — | 2.5 | **Warning** | 2 | — | Warning |
| [JUNG](gle77/stations/jung.md) | — | 4.5 | **Watch** | 1 | — | Watch |
| [JUNG1](gle77/stations/jung1.md) | — | 2.5 | **Alert** | 4 | 10:40 | Alert |
| [KERG](gle77/stations/kerg.md) | — | 2.5 | **Alert** | 17 | 10:44 | Alert |
| [KIEL](gle77/stations/kiel.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [KIEL2](gle77/stations/kiel2.md) | — | 2.5 | **Alert** | 6 | 10:22 | Alert |
| [LMKS](gle77/stations/lmks.md) | — | 2.5 | **Alert** | 8 | 10:28 | Alert |
| [MCMU](gle77/stations/mcmu.md) | — | 2.0 | **Unavailable** | 0 | — | Unavailable |
| [MCRL](gle77/stations/mcrl.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [MGDN](gle77/stations/mgdn.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [MOSC](gle77/stations/mosc.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [MRNY](gle77/stations/mrny.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [NAIN](gle77/stations/nain.md) | — | 2.5 | **Alert** | 17 | 10:15 | Alert |
| [NANM](gle77/stations/nanm.md) | — | 3.0 | **Unavailable** | 0 | — | Unavailable |
| [NEU3](gle77/stations/neu3.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [NEWK](gle77/stations/newk.md) | — | 2.0 | **Alert** | 17 | 10:12 | Alert |
| [NRLK](gle77/stations/nrlk.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [NVBK](gle77/stations/nvbk.md) | — | 2.0 | **Unavailable** | 0 | — | Unavailable |
| [OULU](gle77/stations/oulu.md) | — | 2.0 | **Alert** | 17 | 10:16 | Alert |
| [PWNK](gle77/stations/pwnk.md) | — | 2.0 | **Alert** | 17 | 10:27 | Alert |
| [ROME](gle77/stations/rome.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [SANA](gle77/stations/sana.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [SOPB](gle77/stations/sopb.md) | — | 2.5 | **Alert** | 17 | 10:15 | Alert |
| [SOPO](gle77/stations/sopo.md) | — | 2.5 | **Alert** | 17 | 10:14 | Alert |
| [TERA](gle77/stations/tera.md) | — | 2.5 | **Warning** | 2 | — | Warning |
| [THUL](gle77/stations/thul.md) | — | 2.0 | **Alert** | 7 | 11:16 | Alert |
| [TXBY](gle77/stations/txby.md) | — | 3.0 | **Watch** | 1 | — | Watch |
| [YKTK](gle77/stations/yktk.md) | — | 2.5 | **Alert** | 16 | 10:35 | Alert |

[Download the derived 40-station summary](../data/gle77_station_summary.csv).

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
