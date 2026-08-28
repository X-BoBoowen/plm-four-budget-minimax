# TB-1 Ordered Fatal-Gate Results

**Controlling rule:** gates are evaluated in order. A first failure terminates
the object; later gates are not scored and no repair changes the frozen card.

## TB1-S01 — Critical generalized smoothness for Adam

| Gate | Result | Evidence-based reason |
|---|---|---|
| `G1 Source identity` | PASS | Official final theorem, Assumption 2, algorithm, exponent, and stationarity conclusion were extracted and metadata-verified. |
| `G2 ML regime consequence` | PASS | `rho=2` is a critical local-curvature-growth regime; deciding whether Adam's normalization crosses it changes when a default deep-learning optimizer has a trajectory-level convergence guarantee. |
| `G3 Native interface` | PASS | The boundary retains source Adam, stochastic first-order access, noise model, and output; no Hessian, optimum, or hidden oracle is added. |
| `G4 One-boundary discipline` | PASS | Only `rho<2` is changed to `rho=2`; optimizer, access, and conclusion stay fixed. |
| `G5 Collision` | PASS (preliminary) | The closest critical-`rho=2` primary result is for GD/SGD, not Adam. No direct same-field collision was verified. Non-hit carries zero novelty credit. |
| `G6 Nonstandardness` | PASS | At the critical exponent the adaptive denominator and momentum interact with the curvature-growth recursion; this is not a routine constant change or direct smoothness-theorem substitution. |
| `G7 Shared positive/negative bridge` | PASS (risk noted) | Both branches ask whether Adam's normalization prevents critical gradient escape. A single critical trajectory mechanism can yield either a global inequality or a native escaping orbit. |
| `G8 Finite representativeness` | PASS | A full-class critical Lyapunov inequality directly supplies the missing source proof step; a certified one-dimensional member directly refutes the uniform extension. No toy non-hit is proposed as a certificate. |
| `G9 Natural negative side` | PASS | A `rho=2` failure would align with the adjacent GD/SGD critical boundary and admits an interpretable minimal trajectory-growth repair, not a hidden oracle. |
| `G10 Paper floor` | PASS | The strongest credible stack is a sharp exponent boundary, Adam-specific necessity/impossibility side, critical normalization explanation, and optimizer-regime consequence. |

**Disposition:** `SURVIVES PRE-PROBE FATAL GATES — ZERO SCIENTIFIC CREDIT`.
This is eligibility evidence only; no theorem truth, novelty, or proof
feasibility has been established.

## TB1-S02 — Dependence boundary in mixture-based ICL

| Gate | Result | Evidence-based reason |
|---|---|---|
| `G1 Source identity` | PASS | Assumption 2, Theorem 2, model, margin/KL conditions, and PAC conclusion were verified in the official final source. |
| `G2 ML regime consequence` | PASS | Dependence among prompt segments is meaningful for language-like sequences and affects whether ICL reduces to task identification. |
| `G3 Native interface` | PASS | The frozen challenge retains the pretrained predictor and prompt access and does not reveal latent task labels. |
| `G4 One-boundary discipline` | PASS | Only Assumption 2's approximate concatenation independence is challenged. |
| `G5 Collision` | PASS (preliminary) | No returned primary theorem matched the source's exact mixture/string interface and dependence replacement. Non-hit supplies no novelty credit. |
| `G6 Nonstandardness` | **FAIL** | The only frozen positive route replaces an independent-increment Hoeffding step by standard Markov/martingale concentration and then reuses the source proof. Without a separately source-supported nonstandard dependence object, the claimed boundary is presently a routine concentration weakening; inventing one after freeze would be theorem drift. |

**First fatal gate:** `G6 — Nonstandardness`.  
**Disposition:** `SOURCE KILL — ZERO CREDIT`.  
`G7`--`G10` are not evaluated. The object is not repaired or replaced.

## TB1-S03 — Initialization boundary for exact mean-field GN

| Gate | Result | Evidence-based reason |
|---|---|---|
| `G1 Source identity` | PASS | Proposition 3, equation-(7) threshold, continuous-time exact GN setting, and conclusion were verified in the official final source. |
| `G2 ML regime consequence` | PASS | Removing linear-layer pre-optimization would change the theorem from fine-tuned initialization to ordinary initialization in a feature-learning regime. |
| `G3 Native interface` | PASS | The object preserves exact GN/model/data access and adds no hidden optimum oracle. |
| `G4 One-boundary discipline` | PASS | It removes only the near-optimal initial linear-layer threshold; discrete/stochastic/regularized variants are explicitly excluded. |
| `G5 Collision` | PASS (preliminary) | Neighboring results change kernel, regularization, Jacobian nondegeneracy, or model class; no direct same-setting removal was verified. Non-hit carries zero novelty credit. |
| `G6 Nonstandardness` | PASS | Controlling a moving mean-field NTK away from singularity under nonlocal exact GN motion is not a routine perturbation once small initial residual is removed. |
| `G7 Shared positive/negative bridge` | **FAIL** | The frozen card itself anticipates two independent breakthroughs: a global positive NTK-recovery theorem and a representative singularity/blow-up construction. The proposed finite microcosm lacks a representativeness argument for the positive full-class statement, so the branches do not share one decision-changing bridge. |

**First fatal gate:** `G7 — Shared positive/negative bridge`.  
**Disposition:** `SOURCE KILL — ZERO CREDIT`.  
`G8`--`G10` are not evaluated. The object is not repaired or replaced.

## Aggregate

- Frozen: `3`.
- Survived all gates: `1` (`TB1-S01`).
- Killed: `2` (`TB1-S02` at `G6`; `TB1-S03` at `G7`).
- Replacement or slot transfer: `0`.
