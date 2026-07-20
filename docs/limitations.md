# Limitations and Roadmap

## Current limitations

- Archived station timestamps cannot reproduce Athens arrival or server time.
- Present-day `ori` and `revori` may differ from data visible during the original
  operational event.
- Station coverage varies strongly by year; early events may have fewer than
  half of the 40 configured stations available.
- Athens defines a baseline of 60 one-minute
  measurements<sup>[?](data.md#one-minute-measurements)</sup> but the
  public papers do not explicitly specify how incomplete baselines are handled.
  This reproduction currently uses a strict 60/60 interpretation. A single
  missing point can block one station's threshold for up to 60 minutes, which is
  a plausible but not yet tested contributor to some near misses or FNs.
- Canonical mode does not apply isolated-spike, dropout or station-quality
  filtering beyond treating missing, non-finite and nonpositive readings as
  invalid for threshold calculations. A transient NM data spike can therefore
  contribute to an exceedance if it is present in the archived one-minute input,
  while a transient dropout can suppress threshold computation or consecutive
  exceedance counts. Spike-aware filtering is retained only in `legacy_qc`
  sensitivity runs and is not mixed into canonical results.
- The frozen 2014 network omits newer high-altitude polar stations, for example
  Dome C `DOMC`/`DOMB`, that may be important for weak recent events. Adding
  those stations would be an extended-network sensitivity test rather than part
  of the canonical 2014 reproduction.
- GLE72 remains an FN even though Athens reported a General Alert. Current
  archived data produce Station Alerts at THUL and INVK but not a third
  qualifying station in the 15-minute window.
- GLE75 and GLE76 are weak-event FNs under the frozen network and thresholds.
- The 2019 quiet-year pilot found no General Alerts, but the longer 2013–2025
  continuous scan remains pending, so long-term false-positive performance is
  not yet established.

## Roadmap boundary

Future work may compare alternative station sets, thresholds, causal quality
controls or other observations against this baseline. Those changes must use a
new named algorithm mode and may not overwrite canonical results.

The immediate missing-data sensitivity next step is to rerun every GLE with
60/60, 59/60 and 58/60 baseline completeness while freezing every other
parameter, then compare TP/FN timing and quiet-period false alerts. The relaxed
runs must be labeled sensitivity analyses; they cannot be presented as a more
faithful Athens rule without additional evidence.

Real-time service behavior, data delay, arrival replay, Alert++, Forbush
decreases and satellite inputs are intentionally outside this release.
