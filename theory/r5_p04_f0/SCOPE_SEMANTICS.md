# Scope Semantics

Status: frozen semantic contract before finite-domain derivation  
Frozen at: 2026-08-11T20:14:49.2694710+08:00

## 1. Probability space and scopes

Work on a finite probability space carrying `(X,Z,Y)`. A balance scope is a finite-valued random variable `S`, equivalently the sigma-field `sigma(S)`. A cell is required to have positive probability. The router observes `X`, not necessarily `S` or `Z`; conditioning on `S` is an aggregation operation used by the objective.

- Global scope: the trivial sigma-field, so `E[g|S]=Eg`.
- Domain scope: `S=Z` only when domain identity is part of the declared batching/aggregation protocol; this does not give `Z` to the router.
- Sequence or micro-batch scope: `S` is the sequence/packing cell that determines which tokens share load statistics.
- A finer scope `T` refines `S` when `sigma(S) subseteq sigma(T)`.

Changing scope changes a population functional; it is not described as gradient-noise-only.

## 2. Selected squared-soft semantics

For a measurable soft gate `g(X) in Delta_E` and declared target `u in Delta_E`,

`L_S^sq(g)=E ||E[g|S]-u||_2^2`.

The target may be nonuniform. The scope-minus-global difference is independent of `u`:

`D_S(g)=L_S^sq(g)-||Eg-u||^2=E||E[g|S]-Eg||^2`.

When the global mean is constrained or parameterized as `Eg=u`, the absolute scope loss equals `D_S`.

## 3. Native hard-soft semantics

For discrete dispatch `h(X)` and soft probabilities `p(X)`,

`L_S^bil=E_S <E[h|S],E[p|S]>`.

Its scope difference is

`E_S <E[h|S]-Eh,E[p|S]-Ep>`.

The hard statistic is not silently identified with `p`. Stop-gradient through a computed hard statistic changes optimization derivatives but not this population algebra. This branch is not called a variance penalty.

## 4. Refinement semantics

For squared soft balancing and `sigma(S) subseteq sigma(T)`, orthogonal projection in `L2` gives

`D_T-D_S=E||E[g|T]-E[g|S]||^2 >= 0`.

Equality holds exactly when `E[g|T]=E[g|S]` almost surely. The statement allows unequal cell probabilities and arbitrary finite partitions.

No corresponding monotonicity is assumed for hard-soft bilinear balancing. Its refinement increment is a cross inner product and can be negative.

## 5. Observable specialization order parameter

Specialization is measured without latent proper-expert labels by routing variation across declared observed scopes:

`Spec_S(g)=E||E[g|S]-Eg||^2`.

It is permutation-invariant and observable from router outputs and scope membership. `Spec_S=0` means only that conditional routing means agree; it does not mean experts are identical or that token-level routing is uniform.

## 6. Normalization and coefficient discipline

The selected repository loss omits the source factor `1/2`. Additive simplex constants are discarded; multiplier changes are never discarded. Every threshold below uses `L_S^sq` as displayed. Switch/GShard factors such as `E` are not transferred to this branch.

## 7. Non-meaning

The scope is not a hidden correct-expert label, an oracle assignment, or a free router input. The population conditional expectation is an analysis/aggregation object. Claims about finite-sample estimation, minibatch dependence, top-k discontinuities, capacity, or training dynamics require separate authorization.
