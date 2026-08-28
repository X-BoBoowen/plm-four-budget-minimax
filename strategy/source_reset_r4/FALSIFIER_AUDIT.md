# SOURCE-RESET-R4 Finite-Falsifier Audit

## R4-C01

- **Proposed object:** one-dimensional separated Gaussian mixtures with localized score perturbations.
- **Actual decisive object:** the unperturbed symmetric two-Gaussian OU path in `PARAMETER_SANITY_AUDIT.md`.
- **Positive certificate:** exact score-topology calculation shows the Card's K-basin object ceases to exist for an admissible horizon.
- **Negative certificate:** not needed after G2 kill.
- **Status:** analytic kill, not a search result.

## R4-C02

- **Proposed object:** `k=2,n=2,l=1,d=2` joint pMoE, split into ReLU/top-1 regions.
- **Would-be positive certificate:** a positive-measure initialization region plus a source-admissible minibatch event that is invariant, cyclic, or wrongly specialized through `T`.
- **Would-be negative certificate:** a finite complete partition of *all* relevant initialization/data/minibatch trajectories together with a Lyapunov inequality forcing cone entry.
- **Fatal issue:** no theorem reduces the Card's arbitrary `m,N,B,T`, continuous Gaussian initialization, stochastic minibatch sequences, and distribution-wide future-routing event to this finite minimal family. Softmax and continuous ReLU dynamics do not automatically yield a finite rational state space. A no-counterexample result in the small system would not decide the central lemma.
- **G5 result:** `KILL — FALSIFIER IS ONE-SIDED AND NOT REPRESENTATIVE`. No enumeration was run.

## R4-C03

- **Object:** the eight-atom calibrated covariate-shift pair in `PARAMETER_SANITY_AUDIT.md`.
- **Positive certificate:** exact calibration at each predicted probability; identical entropy shift and update; invariant conditional labels within each world; opposite cross-entropy-risk derivatives.
- **Failure certificate:** exhaustive within the frozen construction because the four group derivatives are explicit signed expressions in `a=log 4` and `b=log(3/2)`; there is no numerical solver or search.
- **Status:** exact finite G2 kill.

## Global falsifier conclusion

R4-C02 was the only Card reaching G5 and failed the two-sided decisiveness requirement. Search non-hit, floating-point evidence, and timeout were never used.
