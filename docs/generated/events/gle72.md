# GLE72

> Post-publication positive case evaluated with frozen 2014 parameters.

## Result

| Field | historical_ori (primary) | offline_revori (sensitivity) |
|---|---:|---:|
| Outcome | **FN** | **FN** |
| General Alert | None | None |
| Offset from reference | N/A min | N/A min |
| Available stations | 29/40 | 29/40 |
| Station-minute coverage | 71.0% | 71.1% |

## Event definition

- Official onset: `2017-09-10T16:08:00+00:00`
- Published Alert+ time: `2017-09-10T16:58:00+00:00`
- Evaluation window: `2017-09-10T15:53:00+00:00` to `2017-09-10T18:08:00+00:00` (inclusive)
- Catalog note: None

## Evidence

![Station Alert timeline](../assets/gle72/station_alerts.png)

![Network state](../assets/gle72/network_state.png)

![Threshold evidence](../assets/gle72/threshold_evidence.png)

Selected stations: `THUL, INVK, FSMT, APTY, KERG`. [Compact evidence CSV](../data/gle72_evidence.csv).

## All 40 neutron-monitor stations

`historical_ori` is the primary result. Open a station to inspect its
measurement, baseline mean, threshold, exceedances, Alert hold and the
`offline_revori` sensitivity comparison.

| Station | Athens Station Alert | n_sigma | ori state | ori max run | ori first Alert | revori state |
|---|---:|---:|---:|---:|---:|---:|
| [AATB](gle72/stations/aatb.md) | — | 3.0 | **Quiet** | 0 | — | Quiet |
| [APTY](gle72/stations/apty.md) | 16:47 | 2.5 | **Watch** | 1 | — | Watch |
| [ARNM](gle72/stations/arnm.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [ATHN](gle72/stations/athn.md) | — | 2.5 | **Quiet** | 0 | — | Quiet |
| [BKSN](gle72/stations/bksn.md) | — | 2.5 | **Quiet** | 0 | — | Quiet |
| [BURE](gle72/stations/bure.md) | — | 2.0 | **Unavailable** | 0 | — | Unavailable |
| [CALM](gle72/stations/calm.md) | — | 2.0 | **Warning** | 2 | — | Warning |
| [ESOI](gle72/stations/esoi.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [FSMT](gle72/stations/fsmt.md) | 16:18 | 2.0 | **Watch** | 1 | — | Alert |
| [INVK](gle72/stations/invk.md) | 16:58 | 2.0 | **Alert** | 3 | 16:52 | Alert |
| [IRK2](gle72/stations/irk2.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [IRK3](gle72/stations/irk3.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [IRKT](gle72/stations/irkt.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [JUNG](gle72/stations/jung.md) | — | 4.5 | **Quiet** | 0 | — | Quiet |
| [JUNG1](gle72/stations/jung1.md) | — | 2.5 | **Quiet** | 0 | — | Quiet |
| [KERG](gle72/stations/kerg.md) | 16:53 | 2.5 | **Watch** | 1 | — | Watch |
| [KIEL](gle72/stations/kiel.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [KIEL2](gle72/stations/kiel2.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [LMKS](gle72/stations/lmks.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [MCMU](gle72/stations/mcmu.md) | — | 2.0 | **Unavailable** | 0 | — | Unavailable |
| [MCRL](gle72/stations/mcrl.md) | — | 2.5 | **Quiet** | 0 | — | Quiet |
| [MGDN](gle72/stations/mgdn.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [MOSC](gle72/stations/mosc.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [MRNY](gle72/stations/mrny.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [NAIN](gle72/stations/nain.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [NANM](gle72/stations/nanm.md) | — | 3.0 | **Quiet** | 0 | — | Quiet |
| [NEU3](gle72/stations/neu3.md) | — | 2.5 | **Quiet** | 0 | — | Quiet |
| [NEWK](gle72/stations/newk.md) | — | 2.0 | **Warning** | 2 | — | Watch |
| [NRLK](gle72/stations/nrlk.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [NVBK](gle72/stations/nvbk.md) | — | 2.0 | **Unavailable** | 0 | — | Unavailable |
| [OULU](gle72/stations/oulu.md) | — | 2.0 | **Warning** | 2 | — | Warning |
| [PWNK](gle72/stations/pwnk.md) | — | 2.0 | **Warning** | 2 | — | Warning |
| [ROME](gle72/stations/rome.md) | — | 2.5 | **Watch** | 1 | — | Watch |
| [SANA](gle72/stations/sana.md) | — | 2.5 | **Unavailable** | 0 | — | Unavailable |
| [SOPB](gle72/stations/sopb.md) | 16:58 | 2.5 | **Warning** | 2 | — | Alert |
| [SOPO](gle72/stations/sopo.md) | — | 2.5 | **Warning** | 2 | — | Warning |
| [TERA](gle72/stations/tera.md) | 17:01 | 2.5 | **Warning** | 2 | — | Warning |
| [THUL](gle72/stations/thul.md) | 16:58 | 2.0 | **Alert** | 3 | 16:50 | Warning |
| [TXBY](gle72/stations/txby.md) | — | 3.0 | **Watch** | 1 | — | Watch |
| [YKTK](gle72/stations/yktk.md) | — | 2.5 | **Watch** | 1 | — | Watch |

[Download the derived 40-station summary](../data/gle72_station_summary.csv).

## Interpretation

- Maximum stations in the 15-minute General Alert window: `2`.
- Triggering stations: `none`.
- Completely unavailable stations: `ARNM, BURE, ESOI, KIEL, KIEL2, MCMU, MOSC, MRNY, NRLK, NVBK, SANA`.
- The failure is retained rather than tuned away.

| Station | Max consecutive | Valid minutes | Alert starts |
|---|---:|---:|---:|
| THUL | 3 | 136 | 1 |
| INVK | 3 | 135 | 1 |
| CALM | 2 | 136 | 0 |
| NEWK | 2 | 136 | 0 |
| OULU | 2 | 136 | 0 |
| PWNK | 2 | 136 | 0 |
| SOPB | 2 | 136 | 0 |
| SOPO | 2 | 136 | 0 |

## Reproducibility

- Config hash: `2f25e8c23c8dd359ba233d6ffcd64c3ebc5e0149291bbf30b9d26e23521636d6`
- historical_ori run: `athens_gle_alert_plus_2014_v1_gle72_historical_ori_canonical_2f25e8c2`
- offline_revori run: `athens_gle_alert_plus_2014_v1_gle72_offline_revori_canonical_2f25e8c2`
- Time basis: NMDB station timestamps, not Athens server timestamps.
- Full NMDB count archives are not published in this repository.
