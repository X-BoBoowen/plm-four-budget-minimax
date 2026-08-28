# Phase 2R7 Deep Theorem-Lineage Audit

## R7-G01 lineage

| Lineage object | What is already known | Same central exact arbitrary-deletion interface? | Residual consequence |
|---|---|---|---|
| VC/Littlestone/sample compression | Finite VC gives ordinary sample compression; R7S-01 gives constant-Littlestone classes with linear LU memory. | No | Ordinary learnability/compression cannot be the sought characterization. |
| Eluder dimension | R7S-01 Thm. 4.3 gives `Omega(min{n,e(H)})` for constant `(epsilon,delta)`. | Yes for the lower | Necessary lower proxy only; no central upper. |
| Star number / mergeability | Exact ticketed construction with compact tickets and one central bit. | No | Stronger access; composition forbidden. |
| Version-space compression | Static equality of version spaces; R7S-01 Thm. D.3 derives `s(e+2m+1)`-bit compression from exact central LU. | Only a qualified consequence | A characterization branch cannot merely rename this quantity or omit minimum-identification-set dependence. |
| Teaching/specifying/minimum identification | Identifies hypotheses from labels on selected points. | No | Appears inside D.3 but does not encode arbitrary future deletion responses. |
| Bounded-deletion summaries / coresets | Many approximate optimization and submodular objectives admit summaries depending on deletion budget. | No | Exact realizability and unbounded deletion are decisive differences. |
| Dynamic/turnstile streaming | Linear-sketch and communication tools lower-bound dynamic rank/coverage under update streams. | Not automatically | Offline `Learn(D)` is stronger than one-pass streaming. A reduction must be explicit; no routine collision. |
| Dynamic query evaluation/data structures | General preprocessing/query frameworks characterize problem-specific communication tables. | Formally adjacent | Defining the LU parameter as its communication matrix size is an answer-table/circular characterization and fails the bar. |
| 2025–2026 forward neighbors | No verified post-source primary theorem was located that answers Open Problem 1. | — | `NO DIRECT COLLISION LOCATED — ZERO NOVELTY CREDIT`; not evidence of novelty. |

### G01 collision verdict

- A universal central upper remains an explicit source-level open question.
- A “version-space deletion dimension” defined as the number of distinct answer rows would be standard deterministic one-way communication complexity and is generation-killed.
- A parity/linear-equation separation route is not directly covered by streaming rank theorems because the encoder is offline and the legal deletion query is promised to be a submultiset of its input. It still faces a high routine-reduction/second-bridge risk.

## R7-G02 equivalence matrix

| Structural notion/model | Necessary? | Sufficient? | Adaptive? | Unknown marginal? | Rate | Oracle/access | Exact residual |
|---|---:|---:|---:|---:|---|---|---|
| VC dimension + known `mu` shattering probabilities (R7S-09) | finite VC is natural | Yes | source guarantee covers unrestricted injections under known marginal | No | `O(d^2 log T)` combined in the cited baseline | distribution access/shattering probabilities | Cannot be imported when `mu` is hidden. |
| VC dimension, Yu–Blanchard Thm. 2 | no characterization claim | Yes | Oblivious only | Yes | choose `alpha=1/4`: about `d^2 T^{3/4}` up to logs | class restrictions/weak learners | Adaptive all-VC cell remains. |
| `l`-reduction dimension, Yu–Blanchard Thm. 5 | Not proved | Yes with finite dimension at `l=Theta(d^2 log T)` | Yes | Yes | explicit `T^{3alpha}`/`T^{1-alpha}` tradeoff | enumeration/control of restricted classes | May be infinite/uncontrolled for general finite VC. |
| Resilient score, Edelman–Goel Def. 4.2/Thm. 4.3 | Not proved | Yes | Yes | Yes | `~O(c^{1/(k+1)}(mT)^{1-1/(k+1)}/k)` | score evaluation over version spaces | A sufficient analytic object, not a characterization. |
| Inference dimension | No; higher-dimensional halfspaces can have infinite inference dimension while R7S-10 learns them | Yes via resilient score | Yes | Yes | `~O(k T^{1-1/k})` | comparison-query transcript | Not necessary. |
| Certificate dimension | Not proved | Yes via resilient score | Yes | Yes | explicit parameterized sublinear rate | certificate map/version space | New sufficient relaxation; characterization remains open. |
| VC-1 lower (Edelman–Goel) | — | — | Lower is already oblivious, hence legal against adaptive class | Yes | `Omega(sqrt T)` expected combined | no extra learner access | Rules out stochastic-like logarithmic rates, not sublinearity. |
| Yu–Blanchard lower tradeoff | — | — | Oblivious | Yes | mistake/abstention polynomial tradeoff | native | Does not give linear hard finite-VC class. |
| Star/Littlestone/eluder/teaching | No necessity/sufficiency theorem in this model | No | — | — | — | — | Analogy only. |
| Smoothed adaptive-online reductions | VC-type sufficiency under density bounds | Yes in their model | Yes | sometimes unknown base | sublinear regret | smoothness/base-measure interface | Unlimited injected atoms + hidden clean rounds violate the density model. |
| Selective/PQ/robustly reliable learning | Characterizations in other batch/transductive/poisoning models | Yes in those models | Different | Different | Different | training/test samples or poisoning budget | Not the same sequential filtration/cost. |

### G02 collision verdict

- Yu–Blanchard v2 explicitly asks for `poly(d) T^{1-Omega(1)}` against adaptive adversaries for every VC class.
- Edelman–Goel v1 explicitly asks for a characterizing combinatorial dimension. Their resilient, inference, and certificate objects are sufficient only.
- Yu–Blanchard Thm. 5 already learns linear classifiers in every finite dimension. Any raw branch whose contribution is only higher-dimensional halfspaces is directly below bar/collided with current work.
- No inspected theorem gives an adaptive all-finite-VC upper, a fixed finite-VC linear-hard class, or a necessary-and-sufficient native structural boundary.
- Therefore: `NO DIRECT COLLISION LOCATED — ZERO NOVELTY CREDIT` for the exact remaining cell.

