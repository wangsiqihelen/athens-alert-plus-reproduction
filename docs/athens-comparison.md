# Athens Alert+ and This Reproduction

This project reproduces the published scientific rule where the paper is
explicit and records an implementation decision where it is not. It does not
copy the operational Athens service.

| Aspect | Athens Alert+ | This repository |
|---|---|---|
| Primary source | Operational system described in 2014 | Independent implementation of the paper |
| Station set | Table A2 network | Same frozen 40-entry set |
| Threshold | Station-specific `M + nσ` | Same table values and formula |
| Baseline | 60 minutes, delayed by 5 minutes | Exact inclusive `t-65 ... t-6` window |
| Standard deviation | Convention not stated | `ddof=1`; `ddof=0` named sensitivity |
| Station entry | Three successive exceedances | Same, strict `>` comparison |
| Station duration | 15-minute elapsed window | Fixed 15-minute hold, no extension |
| General Alert | Three stations inside 15 minutes | Three distinct starts, inclusive boundary |
| Data available | Operational NMDB arrivals | Present-day archived `ori`/`revori` |
| Time reference | Operational/server context | Station timestamp only |
| Missing/late data | Operational handling and Go-Back-N | Not evaluated in this release |
| QC details | Not fully public | No additional QC in canonical mode |
| Notifications | Operational service | Out of scope |
| Alert++ | Later system | Out of scope |

## Known reproduction decisions

- The paper does not state whether population or sample standard deviation was
  used. The main result uses `ddof=1` because that was the existing named
  implementation choice; `ddof=0` remains a sensitivity test.
- Table A2 prints JUNG at 4.5 although the search range is described as 1–4.
  The printed table value is preserved.
- The 15-minute boundary is inclusive. Station display hold and network start
  history are represented separately so the boundary is auditable.

## What must not be claimed

These results are not evidence that the code would have issued the same alert
at the same server time as Athens. They do show how the published rule behaves
when applied causally to the archived NMDB tables available today.
