# Data and Provenance

## NMDB observations

The canonical input is one-minute, efficiency-corrected neutron-monitor data
requested from NMDB with `dtype=corr_for_efficiency`. Responses are accepted
only when their headers identify the requested table and data type, report no
averaging and describe a source resolution of one minute or finer. Missing
measurements<sup><a href="#one-minute-measurements">?</a></sup> remain NA.

`historical_ori` is the primary mode because it is closer to what an archived
original-table calculation can observe. `offline_revori` is useful for checking
whether later revisions change a scientific result. It must not replace the
primary result silently.

Neither table records the historical order in which Athens received individual
measurements<sup><a href="#one-minute-measurements">?</a></sup>. This project
therefore evaluates event detection in station time, not notification
timeliness.

<a id="one-minute-measurements"></a>
## What is one measurement or baseline point?

One **measurement**, or **baseline point**, is one station's NMDB value for one
UTC minute. Thus 60 baseline points mean 60 different minutes—not 60 counts in
one minute.

For example, at `16:00 UTC`, the baseline covers `14:55` through `15:54`:

```text
14:55, 14:56, ..., 15:53, 15:54 = 60 expected UTC minute slots (t-65 through t-6)
15:55, 15:56, 15:57, 15:58, 15:59 = five-minute delay (excluded)
16:00 = current measurement being tested (excluded from its own baseline)
```

## Baseline completeness

Athens defines a 60-point baseline ending six minutes before the current
minute, but does not specify how missing points are handled. This reproduction
requires all 60 points; otherwise, that station's threshold is undefined.

Missing values are not filled or interpolated and may block the station's
threshold for up to 60 minutes. Other stations continue to operate. Comparing
60/60 with 59/60 and 58/60 is a [next step](limitations.md), not part of the
current result.

## Run provenance

Every complete run contains:

- the complete resolved configuration and SHA-256;
- event catalog and station configuration hashes;
- normalized input hash;
- NMDB request URLs, raw response paths and hashes;
- requested table, data type and retrieval status;
- source-code hash;
- hashes of every scientific output.

The public website records the run IDs and configuration hash. Large raw files
and Parquet tables remain local.

## Public data policy

The repository publishes compact event summaries, selected evidence CSVs and
derived plots. It does not publish the complete NMDB archive. NMDB states that
the underlying measurements<sup><a href="#one-minute-measurements">?</a></sup>
belong to the individual data providers and are available for non-commercial
use subject to provider restrictions. Users must acknowledge NMDB and the
contributing monitors.

See [Acknowledgements](acknowledgements.md) and the
[NMDB website](https://www.nmdb.eu/) before redistributing data products.
