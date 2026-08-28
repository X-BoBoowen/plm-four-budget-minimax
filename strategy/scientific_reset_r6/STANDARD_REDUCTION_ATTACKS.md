# SCIENTIFIC-RESET-R6 Standard-Reduction Attacks

**Status:** frozen at `2026-08-12T12:31:15.2272774+08:00`.

For every Program, the audit must write an explicit map from native variables and quantifiers to each candidate standard object, or identify a concrete obstruction. “The standard theory does not discuss ML” is not an obstruction. If a full reduction exists and the remainder is below the paper floor, use `KILL — STANDARD REDUCTION` before probes.

## R-A — Convex duality / induced regularization

Attempt maps to nuclear, atomic or group norms; convex conjugates; KKT/zero-subgradient tests; mirror descent; and regularization paths. Record the transformed variable, feasible set, polar/dual, and whether the native algorithm disappears.

## R-B — Spectral/kernel/linear algebra

Attempt maps to eigenvalue thresholds, low-rank approximation, graph spectral truncation, NTK/fixed features, Schur complements/Hessians, and standard matrix products. Record whether the claimed controller is only a spectrum or quadratic form and whether two native instances with the same object can differ.

## R-C — Statistical identifiability

Attempt maps to Le Cam/two-world, no-free-lunch, sufficiency/data processing, and ordinary PAC/generalization/stability. Record the native transcript, parameter pair, divergence, and whether algorithmic interaction adds structure beyond indistinguishability.

## R-D — Probability / stochastic processes

Attempt maps to iid order statistics, affine Markov recursions, coupon collector, martingale concentration, renewal/queueing, and branching processes. Record independence, stationarity and fixed-transition assumptions, then test whether the ML algorithm changes the sampling law or state representation.

## R-E — Information / communication complexity

Attempt maps to indexing, set disjointness, streaming sketches, rate-distortion, Fano, and data processing. The reduction must preserve the exact native input, interaction, allowed memory/oracle, output, and error criterion. A lower bound under a different oracle is invalid.

## R-F — Dynamical systems

Attempt maps to textbook local bifurcation, linear stability, potential descent, and standard replicator/gradient-flow portraits. Record the state space, vector field/map, invariant, and whether the proposed ML result survives after quotienting ordinary phase-portrait facts.

## ML-specific remainder test

A Program survives only if it freezes legal instances `I1,I2` such that a specified standard surrogate is exactly matched while native ML behavior differs. The difference must arise from adaptive dependence, composition, algorithm--data interaction, discrete selection, path dependence, nonlinear feature creation, structured memory access, or conditioning feedback. The witness must be source-native, non-artificial, theorem-relevant, and independently provable or refutable.

## Reduction matrix labels

- `DIRECT`: same input/access/object/quantifiers/conclusion.
- `EQUIVALENT`: invertible or conclusion-preserving change of variables.
- `STANDARD COROLLARY`: one standard theorem plus routine substitution.
- `PARTIAL`: some clauses reduce but a theorem-relevant native remainder remains.
- `INVALID MAP`: access, quantifier, or native-behavior mismatch is explicitly demonstrated.
- `UNRESOLVED`: no credit; cannot support advancement without a bounded proof obligation.

