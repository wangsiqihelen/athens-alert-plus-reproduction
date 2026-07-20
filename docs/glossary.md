# Glossary and Data Definitions

| Term | Definition in this project |
|---|---|
| GLE | Ground Level Enhancement: a solar energetic particle event observed by ground-based neutron monitors. |
| NM | Neutron monitor. A station/instrument measures secondary particles produced by cosmic rays in the atmosphere. |
| NMDB | Neutron Monitor Database, the source of the one-minute station measurements<sup>[?](data.md#one-minute-measurements)</sup> used here. |
| Station/instrument | The unit counted by the Alert+ network. Codes are frozen from published Table A2. |
| `ori` | NMDB original table requested through `historical_ori`; the primary archived-data approximation. |
| `revori` | NMDB revised-original virtual table requested through `offline_revori`; includes later revisions. |
| Station time | UTC timestamp attached to the measurement by the station/database. It is the only time basis evaluated here. |
| Baseline | The 60 valid values from `t-65` through `t-6`, inclusive. |
| `n_sigma` | Station-specific multiplier printed in the paper's Table A2. |
| Exceedance | A valid current value strictly greater than `mean + n_sigma × sigma`. |
| Station Alert | State entered on the third consecutive exceedance and held for 15 minutes. |
| General Alert | Network state entered when three different Station Alerts start within 15 minutes. |
| Official onset | Catalog time used as the reference for post-publication event matching. |
| TP | A post-publication GLE with a General Alert inside its inclusive match window. |
| FN | A post-publication GLE without a General Alert inside its match window. |
| Raw FP | A General Alert start outside all GLE truth windows during continuous scanning. |
| FP episode | Raw FP starts merged when separated by no more than six hours. |
| TN | Not defined. The number depends on an arbitrary choice of negative time unit and is not reported. |
| Coverage | Valid station-minutes divided by 40 stations times the number of minutes in the evaluation window. |
| Canonical | The frozen paper-rule branch without additional QC or cooldown. |
| Legacy QC | Earlier repository behavior kept only for regression comparison. |
