# Athens GLE Alert+ 2014 Reproduction Specification

## Purpose and sources

The canonical implementation follows Souvatzoglou et al., *Space Weather* 12,
633–649 (2014), DOI
[10.1002/2014SW001102](https://doi.org/10.1002/2014SW001102). The detailed GLE72
comparison uses Mavromichalaki et al. (2018), DOI
[10.1029/2018SW001992](https://doi.org/10.1029/2018SW001992). Event definitions
are recorded in the versioned catalog with their source and retrieval date.

The implementation is an offline, station-time reproduction. It does not claim
to reproduce the private operational environment, data-arrival sequence, server
clock, notification time or undocumented handling of the Athens service.

## Frozen canonical parameters

| Parameter | Value |
|---|---:|
| Station/instrument set | 40 Table A2 entries |
| Baseline length | 60 one-minute measurements<sup>[?](data.md#one-minute-measurements)</sup> |
| Baseline delay | 5 minutes |
| Required baseline points | Strict 60/60 completeness rule used in this reproduction<sup>[?](data.md#one-minute-measurements)</sup> |
| Standard deviation | `ddof=1` |
| Station threshold | published station-specific `n_sigma` |
| Station Alert entry | 3 consecutive strict exceedances |
| Station Alert hold | 15 minutes |
| General Alert | 3 different Station Alert starts |
| General Alert window | 15 minutes, inclusive |
| Canonical QC | positive finite values and the reproduction's strict complete-baseline interpretation |
| Detection cooldown | none |

JUNG remains at `n_sigma=4.5`, exactly as printed in Table A2, although the
parameter-search text describes a scan from 1 to 4. The standard-deviation
convention is not stated explicitly in the paper. `ddof=1` is the named primary
choice and `ddof=0` is sensitivity-only. Likewise, the paper defines sixty
one-minute measurements<sup>[?](data.md#one-minute-measurements)</sup>
but does not explicitly state how incomplete baselines are handled. Requiring
60/60 is this reproduction's strict interpretation, not a published Athens
missing-data rule.

## Causal threshold calculation

For station `s` and minute `t`:

```text
baseline_s(t) = values_s[t-65 ... t-6]
M_s(t)        = mean(baseline_s(t))
sigma_s(t)    = std(baseline_s(t), ddof=1)
threshold_s(t)= M_s(t) + n_s * sigma_s(t)
exceeds_s(t)  = value_s(t) > threshold_s(t)
```

Both endpoints of the baseline are included. The current value never enters
its own baseline. Under the strict interpretation used here, a missing baseline
value invalidates the threshold. A missing, non-finite or nonpositive current
value cannot increase the consecutive count.
Appending future observations must not alter any earlier output.

## Station Alert state machine

Before Station Alert entry, the levels are:

| Consecutive exceedances | Level |
|---:|---|
| 0 | quiet |
| 1 | watch |
| 2 | warning |
| 3 | alert |

The third consecutive exceedance creates exactly one `station_alert_started`
event. The station then remains in Alert for 15 elapsed minutes, represented by
elapsed values 0 through 14. Exceedances during the hold do not extend it or
create another start. At the 15-minute expiry the station returns to Quiet and
a later alert must accumulate a new three-point sequence.

This fixed hold is essential. An earlier prototype ended Alert on the first
non-exceeding minute, shortening the station intervals and causing false
network-level misses. That behavior is not canonical and is retained only in
the legacy branch.

## General Alert state machine

Every Station Alert start opens or joins the 15-minute network window. The
network is Quiet with zero eligible station starts, Watch with one, Warning
with two and Alert with at least three different station/instrument entries.

A General Alert starts when the third qualifying station enters Station Alert.
The maximum and minimum Station Alert start times must differ by no more than
15 minutes. Exactly 15 minutes qualifies; a later minute does not. Station code
ordering breaks simultaneous ties deterministically. Detection has no cooldown.

The network retains recent Station Alert starts separately from the display of
currently active Station Alert intervals. This makes the inclusive 15-minute
boundary explicit and preserves state correctly across processing chunks.

## Data modes

- `historical_ori` requests NMDB `ori` with `corr_for_efficiency`. It is the
  primary archived-data approximation.
- `offline_revori` requests NMDB `revori` with `corr_for_efficiency`. It includes
  later revisions and is a sensitivity result.

Both modes use UTC station timestamps. Neither should be described as a real-
time replay. Missing values remain missing and are never interpolated.

Each run records the request URL, raw file and SHA-256, table, data type,
resolution, normalized input hash, full configuration hash and source hash.
Cached normalized inputs may be reprocessed only when their retrieval manifest
is present.

The present implementation does not interpolate or forward-fill missing values.
A future sensitivity study will compare 59/60 and 58/60 against the canonical
60/60 result while holding all other parameters fixed.

## Canonical versus legacy

Canonical mode does not apply isolated-spike filtering, whole-event missingness
classification, degraded-station exclusion, station cooldown or future-aware
quality rules. `legacy_qc` preserves those earlier choices solely for regression
comparison and must never be mixed into canonical summaries.

## Reproduction checks

The 2014 study reported 12 detections among GLE59–GLE71 and missed GLE68. With
the 15-minute Station Alert hold, the present `historical_ori` reproduction
obtains the same 12/13 detection pattern. Alert times can still differ because
today's archive is not the historical operational input stream.

GLE72–GLE77 are evaluated separately as post-publication positive cases. Their
current primary outcomes are three TP (GLE73, GLE74, GLE77) and three FN (GLE72,
GLE75, GLE76). These failures are documented rather than removed by changing
the Table A2 thresholds.
