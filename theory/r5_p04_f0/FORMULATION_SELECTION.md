# Controlling Formulation Selection

Decision frozen at: 2026-08-11T20:14:49.2694710+08:00  
Observation state: native-source formulas inspected; no finite-domain main derivation or counterexample search had been run.  
Amendment rule: append-only, with time, reason, and observation state; the selection criteria may not be relaxed.

## Decision

`SELECT F-A — SQUARED SOFT-BALANCE VIA EUCLIDEAN PHI-BALANCING`.

## Why it clears every legal condition

1. **Native objective.** Chen et al.'s Euclidean `phi(q)=1/2||q||^2` differs from `1/2||q-u||^2` only by the simplex constant `1/(2E)`. Evaluating the source potential per declared scope cell gives the selected objective exactly after a stated factor-two coefficient conversion.
2. **Exact scalar compatibility.** With two domains `z in {-1,+1}`, two experts, `g(z)=((1+tz)/2,(1-tz)/2)`, experts `(+a,-a)`, target `y=z`, and expert ridge `mu a^2`, the selected scope penalty is `t^2/2` and the reduced objective is exactly `mu/(t^2+mu)+(lambda/2)t^2`.
3. **Finite-domain path without a third bridge.** The soft finite-support linear gate/expert model permits exact elimination of expert weights and leaves a matrix resolvent. Conditional projection geometry and this resolvent are the only nonstandard bridges.
4. **Label-free specialization.** The order parameter is conditional variation of observable router probabilities, invariant to expert permutation; no proper-expert label appears.
5. **Beyond textbook Hessian.** The required survival gate is an exact global collapse characterization. A local Schur-complement eigenvalue alone is explicitly insufficient.
6. **Analytic falsifier.** Rational finite-domain models can keep covariance/generalized eigenvalues fixed while changing the simplex-feasible gate radius, testing whether local curvature controls the full phase diagram.

## Rejected forks

- F-B remains scientifically relevant to classic sparse MoE LBL, but its scope increment is sign-indefinite and its hard dispatch would require a separately authorized non-smooth bridge. It cannot be substituted for F-A after results are known.
- F-C is used only to independently derive/check the local curvature of the F-A model. It is not counted as a hybrid formulation.

## Frozen success/failure boundary

The selected branch survives only if it yields a correct nontrivial finite-domain theorem with an exact global component, embeds the scalar kernel, survives rational counterexamples, and lacks a direct/equivalent primary-work collision. If only the conditional-variance identity or a routine local Hessian criterion survives, the mandated terminal is a Kill.
