# Validation Protocol

## Two event groups

GLE59–GLE71 are the events used to develop the published parameters. They are
reported as `development_reproduction`. Recovering the published 12 detections
and GLE68 miss checks implementation fidelity but cannot estimate independent
predictive performance.

GLE72–GLE77 are `post_publication_validation`. Every one is treated as a
positive event. The main result uses `historical_ori`; `offline_revori` is
reported beside it.

## Event matching

For post-publication events, the inclusive match window runs from 15 minutes
before official onset through 120 minutes after onset. The first General Alert
inside the window produces one TP. No General Alert produces one FN. Additional
starts in the same window are reported but do not add TP.

## False alerts

Event windows cannot measure false alerts. A continuous scan is required.
Outside all truth windows, each General Alert start is a raw FP. Consecutive raw
FP starts separated by no more than six hours form one operational FP episode.

A complete 2019 quiet-year pilot covers 525,600 analysis minutes and finds zero
raw General Alert starts and zero operational FP episodes. Thirty of the frozen
40 stations have at least one valid minute; overall station-minute coverage is
68.86%. This supports the pipeline smoke test but does not replace the planned
2013–2025 scan. The project does not report TN, accuracy or specificity.

## Current result

| Event | Primary outcome | Primary Alert |
|---|---:|---:|
| GLE72 | FN | None |
| GLE73 | TP | 2021-10-28 16:10 UTC |
| GLE74 | TP | 2024-05-11 02:07 UTC |
| GLE75 | FN | None |
| GLE76 | FN | None |
| GLE77 | TP | 2025-11-11 10:15 UTC |

This gives 3 TP, 3 FN and 50% event recall. Each FN page retains its closest
station-level evidence instead of adjusting the published thresholds.
