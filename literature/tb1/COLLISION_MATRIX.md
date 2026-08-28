# TB-1 Preliminary Theorem-Level Collision Matrix

**Scope:** three frozen, mechanically budgeted collision batches only.  
**Status:** `PRELIMINARY SCREEN — SEARCH NON-HIT IS NOT NOVELTY EVIDENCE`

| Object | Closest primary item | Input/access comparison | Assumption comparison | Conclusion comparison | Collision verdict |
|---|---|---|---|---|---|
| `TB1-S01` | Li, Rakhlin, Jadbabaie (2023), *Convergence of Adam Under Relaxed Assumptions* | Exact frozen source: stochastic first-order Adam. | Source requires generalized-smoothness exponent `rho<2`; frozen boundary is `rho=2`. | Source gives high-probability stationarity and trajectory boundedness below the critical exponent. | Source defines, but does not resolve, the frozen boundary. |
| `TB1-S01` | Li, Qian, Tian, Rakhlin, Jadbabaie (2023), *Convex and Non-convex Optimization Under Generalized Smoothness* | First-order GD/SGD, not Adam's momentum/coordinate normalization. | Same generalized-smoothness family; includes a necessity/lower-bound phenomenon at critical `rho=2` for GD/SGD. | Establishes a nearby critical boundary, not the same optimizer theorem. | `ADJACENT, NOT DIRECT`: raises collision density and supports criticality, but does not answer the Adam boundary. |
| `TB1-S01` | Classical Adam divergence/counterexample results | Often deterministic or stochastic first-order access, but parameter rules and objective classes vary. | Usually smoothness/step-size or effective-stepsize conditions different from the frozen `rho=2`-only change. | Nonconvergence of Adam variants in other regimes. | No returned primary theorem matched all optimizer, assumptions, and critical-exponent fields. Non-hit gives no novelty credit. |
| `TB1-S02` | Wies, Levine, Shashua (2023), *The Learnability of In-Context Learning* | Frozen pretrained predictor and prompt-string access. | Assumption 2 is the challenged approximate-independence condition. | Efficient PAC in-context learnability. | Source defines the boundary and does not give the dependence replacement/necessity result. |
| `TB1-S02` | Later noisy/linear/latent-concept ICL theory returned by the batch | Interfaces vary: explicit linear tasks, stylized transformers, training dynamics, or noise models. | Noise, dimension, architecture, or task diversity rather than the same within-concept concatenation-dependence condition. | Often prediction/generalization under a different learner/model. | No direct same-interface theorem verified; literature density is high and the likely positive route resembles standard dependent concentration. |
| `TB1-S03` | Arbel, Menegaux, Wolinski (2023), Propositions 1 and 3 | Exact deterministic continuous-time GN in the same network/model. | Proposition 3 adds the near-optimal linear-layer threshold; Proposition 1 assumes global existence. | Conditional/global linear convergence. | Source exposes the initialization/no-blow-up gap; does not remove it. |
| `TB1-S03` | Fixed-NTK, regularized GN, nondegenerate-Jacobian, and linear-network results cited by the source | Usually fixed-kernel, regularized, finite-dimensional, discrete/inexact, or non-over-parameterized access/settings. | Maintain kernel nondegeneracy or change dynamics rather than remove only equation (7). | Global/local convergence in neighboring regimes. | No direct same-setting collision verified; changing to these regimes would be theorem drift. |

## Mechanical query integrity

- Collision batches: `3/3`; exact queries: `12/12`.
- Each batch used only the four frozen templates and the corresponding
  provisional object's literal phrases.
- No synonym, favorable reformulation, extra venue, or replacement query was
  introduced.
- Collision screening is preliminary. It neither proves novelty nor certifies
  that no 2024--2026 result exists outside returned records.
