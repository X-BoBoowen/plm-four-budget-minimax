# PMOE-C0 One-Bridge Dependency-Cut Audit

## Dependency graph

| Node | Required output | Classification | Evidence |
|---|---|---|---|
| Good Gaussian initialization | enough active expert features | `SOURCE-BACKED` | Equations (7)--(8), H.1--H.3 |
| Initial class/expert alignment | signed task signal exists at finite width | `SAME CENTRAL BRIDGE` | must be coupled to router/expert bootstrap |
| Router-gradient drift | discriminative score advantage grows | `SAME CENTRAL BRIDGE` | Equation (26), but sign is state dependent |
| Expert-gradient drift | informative expert advantage grows | `SAME CENTRAL BRIDGE` | Appendix H conditional on routed data |
| Bootstrap entry | reach a proper-routing region early | `INDEPENDENT NEW BRIDGE` | no source theorem; circular coupling |
| Correct cone | strict source-native margin, all population inputs | `INDEPENDENT NEW BRIDGE` | Assumption 4.4 has no margin |
| Cone invariance | persist through subsequent stochastic updates | `SAME CENTRAL BRIDGE` only if one joint potential proves entry and invariance; otherwise independent | no such potential is supplied |
| Finite-sample martingale control | empirical drift tracks population drift | `INDEPENDENT NEW BRIDGE` unless a precise off-the-shelf theorem matches the adaptive Top-`l` process | no matching cited theorem found |
| Minibatch dependence | control reuse through `T=N/B` | `SAME CENTRAL BRIDGE` or martingale node | source H.4 is conditional, not router recovery |
| Uniform pattern-ball routing | finite training implies all-support routing | `INDEPENDENT NEW BRIDGE` | needs margin plus covering/uniform geometry |
| Conditional expert descent | loss decreases once proper routing holds | `SOURCE-BACKED` | H.1--H.4/F.5 mechanism |
| Sufficient post-entry horizon | enough H.4 steps after `T'` | `INDEPENDENT NEW BRIDGE` as a source-theorem correction | absent from Assumption 4.4/Theorem 4.5 |
| Natural validation | CPU-scale witness of recovery/collapse | `STANDARD WITH CITED THEOREM` only after a theorem specifies the statistic | cannot supply proof |

## Irreducible cut

Even granting a single new joint potential for expert/router bootstrap entry
and cone invariance, two obligations remain logically independent:

1. a strict uniform lift from finite samples to every input in the continuous
   pattern balls; and
2. a corrected quantitative relation between entry time and the remaining
   F.5 descent horizon.

The first changes a pointwise stochastic-dynamics statement into a
distribution-wide routing theorem. The second repairs the claimed downstream
implication. Neither follows from a common local drift identity.

## Verdict

The source-gap program does not reduce to one nonstandard bridge. It has at
least joint bootstrap dynamics, population-uniform geometry, and downstream
timing obligations. Independently of the earlier source-support terminal, it
would fail the frozen one-paper-bridge gate.

