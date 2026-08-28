# R6 Literature-Level Reduction Matrix

Legend: `F` full reduction/direct absorption; `P` partial reduction with stated residue; `N` no credible map at this formulation stage. This matrix is preliminary evidence; Program-level maps are in `PREPROBE_GATE_RESULTS.md`.

| Stratum | R-A convex | R-B spectral | R-C identifiability | R-D stochastic | R-E info/comm | R-F dynamics | Controlling issue |
|---|---:|---:|---:|---:|---:|---:|---|
| S1 | N | N | P | F | P | N | controlled branching/tree search absorbs the allocation skeleton |
| S2 | N | P | P | P | F for hard-query chains | N | reachability/pointer chasing absorbs the minimal certificate |
| S3 | N | P | F/P | P | P | N | automata/group actions/circuit learnability already dominate |
| S4 | N | P for fixed features | N | P | N | P/F at one ReLU | nonlinear feature creation remains only beyond the scalar hybrid map |
| S5 | N | F in linear Gaussian regime | N | P | N | F/P | feedback/Taylor/control absorb the bounded formulation |
| S6 | P | F/P | P | N | N | N | Jacobian/subspace/gating/identifiability absorb the candidate controller |

The matrix is deliberately hostile: a `P` can support a Program only if the residual is theorem-level and its ML-specific witness survives. Merely observing that a deep network is nonlinear does not turn a partial reduction into a research contribution.

