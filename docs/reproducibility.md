# Reproduce Locally

## Environment

Python 3.11 or later is required. No cloud service, GPU or paid data source is
needed.

```bash
python -m pip install -e '.[test,docs]'
python -m pytest
```

## Run an event

```bash
glealert alert-plus-run-event \
  --config config/alert_plus_2014.yaml \
  --event-id GLE73 \
  --data-mode historical_ori \
  --algorithm-mode canonical \
  --output-root reports/alert_plus
```

Repeat with `--data-mode offline_revori` for the sensitivity result. Existing
run directories are protected unless `--overwrite` is explicit.

To reuse an existing normalized input, provide `--input`. Its adjacent
`retrieval_manifest.json` is required so the result remains traceable.

## Generate the website

```bash
glealert build-public-site \
  --config config/alert_plus_2014.yaml \
  --results-root reports/alert_plus_offline_baseline_v2 \
  --output docs/generated \
  --quiet-metrics reports/alert_plus/continuous/historical_ori/canonical/2019/confusion_metrics.json

mkdocs build --strict
mkdocs serve
```

The generator refuses runs whose embedded configuration hash does not match the
current canonical configuration. This prevents stale state-machine results from
appearing on the public site.

## Continuous quiet-time pilot

The next validation step is a local 2019 scan:

```bash
glealert alert-plus-run-benchmark \
  --benchmark-kind continuous \
  --yearly \
  --data-mode historical_ori \
  --start 2019-01-01T00:00:00Z \
  --end 2020-01-01T00:00:00Z \
  --config config/alert_plus_2014.yaml \
  --download-root data/alert_plus_continuous \
  --output-root reports/alert_plus
```

This is expected to take hours on a local machine. Completed yearly outputs can
be resumed; full station-state storage is disabled by default.
