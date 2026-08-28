# Phase 2R7 Routine-Composition Collision Audit

## G01 candidate compositions

| Proposed composition | Missing implication | Verdict |
|---|---|---|
| finite VC -> ordinary compression -> central LU | A static reconstruction set need not remain sufficient after an arbitrary subset is deleted. | Invalid; source lower explicitly separates them. |
| bounded star -> mergeable compression -> central LU | The merge tree stores sample-specific tickets; removing them changes the interface. | Invalid/theorem drift. |
| version-space compression -> central LU | Static version-space equality does not provide deletion-invertible state; source proves ticketed sufficiency, not central sufficiency. | Invalid. |
| dynamic turnstile rank lower -> parity LU lower | LU preprocessing is offline and queries are promised legal deleted subdatasets; a reduction must map exact rank instances and storage bits. | Non-routine; potential branch bridge, not prior coverage. |
| one-way communication matrix -> structural characterization | The exact number of response rows trivially characterizes deterministic memory. | Directly circular/answer-table; generation kill. |
| realizability LU upper -> ERM LU upper | Appendix G primarily transfers lower instances and gives ticketed realizable-data schemes; canonical ERM output is additional. | Invalid without a new bridge. |

## G02 candidate compositions

| Proposed composition | Missing implication | Verdict |
|---|---|---|
| oblivious all-VC AbstainBoost -> adaptive all-VC by conditioning | Adaptive injections select restrictions using past clean samples and learner outputs; the empirical shattering estimates are data-dependent. | This is exactly the unresolved implication, not routine. |
| smoothed adaptive-to-oblivious reduction -> injection model | Smoothed inputs obey density domination; injection rounds may be arbitrary atoms and the learner does not know clean rounds. | Access/model mismatch. |
| finite VC -> polynomial number of labelings -> finite reduction dimension | Reduction dimension counts many data-dependent **restricted classes**, not merely labelings by the original class. Sauer–Shelah alone does not supply the bound. | Invalid. |
| certificate dimension -> all finite VC | No theorem bounds certificate parameters by VC alone; higher-dimensional/current examples separate neighboring notions. | Invalid. |
| resilient score -> characterization | Sufficiency is proved, necessity is not; arbitrary learner-to-score extraction is the nonstandard reverse bridge. | Not routine. |
| horizon-indexed finite hard classes -> fixed-class linear hardness | Requires a diagonal union preserving finite VC, fixed timing, and no component leakage. | Invalid absent compilation theorem. |
| oblivious lower -> adaptive lower | Valid monotonic implication when the native interface matches. | Routine but supplies only the source's sublinear-rate lower, not a linear obstruction. |

## S2 dispositions

- `R7-G01: PASSES DIRECT-COLLISION SCREEN`, with high composition and paper-floor risk.
- `R7-G02: PASSES DIRECT-COLLISION SCREEN`, with the precise all-finite-VC adaptive and characterization cells still open in frozen current sources.

Passing means only that no verified direct/routine theorem closes the gap. It provides no novelty claim.

