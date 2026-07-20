# Athens Alert+ Offline Reproduction

This repository is an independent, offline reproduction of the neutron-monitor
algorithm described by Souvatzoglou et al. (2014). Its purpose is to provide a
transparent baseline for later GLE nowcasting research—not to reproduce the
private Athens operational service or to claim real-time alert performance.

**Evidence website:**
[wangsiqihelen.github.io/athens-alert-plus-reproduction](https://wangsiqihelen.github.io/athens-alert-plus-reproduction/)

The canonical implementation freezes the published Table A2 network and uses:

- a 60-minute causal baseline ending five minutes before the current sample;
- station-specific `n_sigma` thresholds;
- three consecutive strict threshold exceedances;
- a 15-minute Station Alert hold;
- three independent Station Alerts inside an inclusive 15-minute window.

`historical_ori` is the primary archived-data result. `offline_revori` is a
sensitivity result using later revisions. Both use NMDB station timestamps;
neither contains Athens arrival/server timestamps.

## Current result

After correcting the Station Alert hold logic, the development-period check
reproduces all 12 published detections and the published GLE68 miss. On the six
post-publication positive events GLE72–GLE77, the frozen 2014 baseline detects
GLE73, GLE74 and GLE77 and misses GLE72, GLE75 and GLE76: 3 TP, 3 FN and 50%
event recall. False-positive rate is not yet established because the continuous
2013–2025 scan has not been completed. A completed 2019 quiet-year pilot found
0 raw General Alerts and 0 operational FP episodes at 68.86% station-minute
coverage. TN is intentionally not reported.

## Install and verify

```bash
python -m pip install -e '.[test,docs]'
python -m pytest
```

Run one event from NMDB:

```bash
glealert alert-plus-run-event \
  --config config/alert_plus_2014.yaml \
  --event-id GLE72 \
  --data-mode historical_ori \
  --algorithm-mode canonical \
  --output-root reports/alert_plus
```

Reprocess a normalized local input without downloading it again:

```bash
glealert alert-plus-run-event \
  --config config/alert_plus_2014.yaml \
  --event-id GLE72 \
  --data-mode historical_ori \
  --algorithm-mode canonical \
  --input path/to/nm_counts_1min.parquet \
  --output-root reports/alert_plus
```

The Parquet file must be accompanied by its `retrieval_manifest.json`.

## Build the evidence website

```bash
glealert build-public-site \
  --config config/alert_plus_2014.yaml \
  --results-root reports/alert_plus_offline_baseline_v2 \
  --output docs/generated \
  --quiet-metrics reports/alert_plus/continuous/historical_ori/canonical/2019/confusion_metrics.json

mkdocs serve
```

The generated site contains one evidence page for every event from GLE59 to
GLE77, static plots, compact CSV evidence and hashes linking each page to its
canonical run. Full NMDB archives, Parquet files and SQLite databases are not
committed.

GLE72 and GLE77 additionally include a linked overview of all 40 configured
stations and one detailed ori/revori evidence page per station.

## Scientific boundaries

- GLE59–GLE71 are a development-period reproduction check, not independent
  validation.
- GLE72–GLE77 are post-publication event cases.
- Event-window tests measure TP and FN only. FP requires continuous scanning.
- No result in this repository measures data transport delay, server issue
  time, or real-time operational performance.
- `legacy_qc`, live and replay modules remain in the source tree for historical
  compatibility, but they are not part of this baseline or the public result.
- Alert++, Forbush decreases, satellite inputs and parameter improvements are
  outside this release.

Start with the [method specification](docs/alert_plus_2014_spec.md),
[glossary](docs/glossary.md), [Athens comparison](docs/athens-comparison.md),
and [validation protocol](docs/validation.md).

## Attribution

This is an independent research implementation and is not affiliated with or
endorsed by the Athens Neutron Monitor Station, NMDB, or the station providers.
See [Acknowledgements and data use](docs/acknowledgements.md) before publishing
results derived from NMDB data.
