# Athens Alert+ Offline Reproduction

This site documents an independent implementation of the 2014 Athens GLE Alert+
method and publishes auditable event-level evidence for GLE59–GLE77.

## What has been reproduced

- the published 40-entry Table A2 station network;
- a causal baseline of 60 one-minute measurements<sup>[?](data.md#one-minute-measurements)</sup>
  (`t-65` through `t-6`), followed by a five-minute gap;
- station-specific sigma thresholds;
- three-point Station Alert entry and a 15-minute Station Alert hold;
- three-station General Alert formation inside 15 minutes.

The development-period result reproduces the published 12 detections and the
GLE68 miss. The independent post-publication event set currently contains 3 TP
and 3 FN. A 2019 quiet-year pilot found no General Alerts; the longer-term
false-positive rate has not yet been established.

[Read the method](method.md){ .md-button .md-button--primary }
[Browse event results](generated/post_publication.md){ .md-button }

## Interpretation boundary

This is offline historical validation using NMDB station timestamps. It does
not measure Athens server time, data latency, notification latency or real-time
operational performance. It is intended as a frozen baseline for later research.

## Current event-level result

| Set | Role | Result |
|---|---|---:|
| GLE59–GLE71 | development-period reproduction | 12 detections + expected GLE68 miss |
| GLE72–GLE77 | post-publication positives | 3 TP / 3 FN / 50% recall |
| 2019 continuous quiet time | false-alert pilot | 0 raw FP / 0 FP episodes |

The source code, configuration, tests and generated evidence are designed to be
reviewed independently. Full NMDB data archives are deliberately kept out of
the public repository.

!!! warning "Incomplete baselines are an open method question"

    The Athens papers define 60 one-minute baseline points but do not explicitly
    say how missing points are handled. The current public result
    uses this reproduction's strict 60/60 interpretation. A missing value can
    block one station's threshold for up to 60 minutes and may contribute to
    near misses or false negatives. Comparing 60/60, 59/60 and 58/60 is a next
    step; no relaxed result is currently claimed.
