# Method

## From one measurement to a General Alert

For every station and minute, Athens Alert+ uses 60 one-minute
measurements<sup>[?](data.md#one-minute-measurements)</sup> ending six
minutes before the current minute. In other words, the baseline for minute `t`
contains the expected UTC minute slots `t-65` through `t-6`. Their mean and
standard deviation define the current threshold:

```text
Th(t) = M(t) + n × σ(t)
```

The current value is a strict exceedance only when it is greater than that
threshold.

```text
Strict 60/60 completeness rule used in this reproduction¹
        ↓
mean + station n_sigma × standard deviation
        ↓
three consecutive strict exceedances
        ↓
Station Alert held for 15 minutes
        ↓
three station starts within 15 minutes
        ↓
General Alert
```

<sup>¹ [What is one one-minute measurement or baseline point, and why is 60/60
an interpretation?](data.md#one-minute-measurements)</sup>

All calculations are causal: later data cannot change an earlier result. There
is no interpolation, forward fill, future-aware QC or detection cooldown in
canonical mode.

## Rule provenance

### Explicitly stated by Athens

- NM data have one-minute cadence.
- Each station updates a moving mean and standard deviation each minute.
- The threshold is `Th(t) = M(t) + n × σ(t)`.
- The baseline consists of sixty one-minute
  measurements<sup>[?](data.md#one-minute-measurements)</sup>, with a
  five-minute delay between the baseline and the current minute. Therefore the
  included minute slots at `t` are `t-65` through `t-6`.

### Interpretation used in this reproduction

- The canonical configuration requires all 60 expected baseline
  points<sup>[?](data.md#one-minute-measurements)</sup>. If any point is
  missing, `baseline_mean`, `baseline_std` and `threshold` are undefined;
  `exceeds_threshold` is false, the consecutive count is zero and that station
  cannot be in Alert because of that minute.
- Missing values are not interpolated or forward-filled.
- `ddof=1` is the primary standard-deviation convention.

The public papers do **not** explicitly specify incomplete-baseline handling,
whether 59/60 or 58/60 is acceptable, whether delayed data cause thresholds to
be recomputed under Go-Back-N, or whether the standard deviation uses `ddof=0`
or `ddof=1`. Therefore the 60/60 requirement is labeled as this reproduction's
strict interpretation, not as an Athens-published missing-data rule.

### Sensitivity analysis — next step

A future sensitivity study should compare 60/60, 59/60 and 58/60 while keeping
the station set, `n_sigma`, delay, station rule and network rule fixed. The
relaxed runs should use only values actually present and should not interpolate
or forward-fill. They must remain sensitivity analyses and must not overwrite
the canonical 60/60 result.

## Why missing data may matter

Under the strict interpretation, one missing station value can prevent that
station from receiving a threshold for up to 60 consecutive minutes while the
missing minute remains in the rolling baseline. The effect is local to that
station; it does not directly switch off the network. However, if fewer than
three other stations form qualifying Station Alerts, the General Alert can be
delayed or missed. This is therefore a plausible contributor to some current
near misses or false negatives, but it has not yet been tested by the planned
sensitivity analysis.

## Why the 15-minute hold matters

The paper states that entering Station Alert triggers an elapsed time window,
and later assessments describe the station as remaining in that mode for 15
minutes. The original prototype in this repository treated Alert as equivalent
to a continuously exceeding run. That prematurely ended the Alert and prevented
three stations from overlapping at network level. The corrected implementation
uses a fixed hold and independently tracks Station Alert starts in the inclusive
network window.

## Outputs

Station outputs include the valid baseline count, baseline, threshold, excess,
consecutive count, level, Alert interval and start/end flags. Network outputs
include current active intervals, station starts eligible in the 15-minute
window, triggering stations and General Alert transitions.

See the [formal specification](alert_plus_2014_spec.md) for exact boundaries.
