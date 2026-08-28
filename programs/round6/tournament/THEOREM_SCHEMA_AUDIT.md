# Gate 0 — Theorem Schema, Dimensions, and Quantifiers

**Status:** `GATE 0 PASSES WITH CORRECTIONS; THEOREM REMAINS ASPIRATIONAL`  
**No claim below is proved or novelty-audited.**

## 1. Audit of the generated schema

The generated display

`R_N(P)-R_* = Θ(N^{-a_app}) + Θ(T_N^{-a_opt(P)})`

cannot be used as written.

1. In noisy proportional regression, model approximation, sample-estimation variance, regularization, optimization transient, and their cross term can all contribute. `a_app` does not absorb them by definition without becoming circular.
2. In the noncommuting setting, population test risk is a bilinear spectral functional; it is not the Laplace transform of the Program Card's scalar empirical measure.
3. `T_N^{-a_opt}` is an optimization-time statement. Its contribution to width scaling is `N^{-χa_opt}` only after declaring `T_N≈N^χ` and proving uniformity along that joint path.
4. Finite-`N` quadratic convergence is geometric when the effective spectrum is bounded away from zero. A power law requires a low-edge joint limit.
5. A sum of two `Θ` terms is not automatic: cross terms may have the same order, cancel, or dominate, and constants must have a uniform sign/lower bound for a matching statement.
6. Uniformity over arbitrary slowly varying functions is unavailable without a quantitative envelope and second-order control.

## 2. Corrected target variables

For a declared problem sequence `θ=(law(X,Y),φ_N,n_N,D_N)` and optimizer sequence `P=(p_N,η_N,T_N,ρ_N)`, define

- `R_Bayes=E[(Y-E[Y|X])²]`;
- `A_N=inf_w E[(φ_N(X)^Tw-Y)²]-R_Bayes`;
- `S_N=R_N(ŵ_N)-inf_wR_N(w)` (statistical/regularization error of the empirical fixed point);
- `O_N(P,T_N)=R_N(w_{T_N})-R_N(ŵ_N)` only as a signed difference, not necessarily nonnegative in population risk;
- `E_N(P,T_N)=R_N(w_{T_N})-R_Bayes` as the target total excess.

The exact finite-dimensional expansion in `EXACT_OBJECT_DICTIONARY.md` is authoritative. A proof must control estimation and cross terms rather than assigning them to `A_N` after observing the answer.

## 3. Corrected aspirational theorem schema

### T0 — exact representation (finite `N`)

For every declared finite instance, express `E_N(P,T_N)` as `A_N` plus the exact bimeasure functional of `(H_N,Σ_N,ŵ_N,w_N°)` and the filter `q_{T_N,N}`. This is an identity, not the new theorem.

### T1 — central deterministic-equivalent bridge

For a preregistered proportional Gaussian/random-feature class `C(α,s,b,γ,…)`, prove that the relevant diagonal and off-diagonal source-weighted bimeasure functionals converge, uniformly on a declared shrinking low-edge window, to deterministic limits. Characterize from population/source regular variation and the empirical spectral filter `p_N` when those limits:

- preserve the risk-relevant edge index;
- change that index;
- preserve the exponent but change only the leading constant/crossover.

This is the sole proposed nonstandard bridge. It is `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

### T2 — sharp risk lattice after T1

Under explicit noncancellation and second-order regular-variation conditions, prove source-specific expansions

`A_N ~ c_A N^{-a_A}L_A(N)`,

`S_N ~ c_S N^{-a_S}L_S(N)`,

and a filtered bimeasure expansion for the joint `T_N=N^χL_T(N)` path. The total exponent is the smallest exponent among nonzero, noncancelling approximation, statistical, optimization, and cross components. It is not preregistered as only `min(a_app,χa_opt)`.

### T3 — optimizer boundary

For one fixed problem sequence and two preregistered optimizer sequences `P,Q`, define an asymptotic width exponent only if

`a(P)=-lim_{N→∞} log E_train[E_N(P,T_N)]/log N`

exists (or state upper/lower exponents separately). Prove:

- an **exponent-change regime:** `a(P)≠a(Q)` because T1 changes the active risk-relevant edge contribution;
- a **prefactor-only regime:** `a(P)=a(Q)` and the leading positive constants differ;
- a **finite-window crossover regime:** fitted slopes differ on a bounded range while the asymptotic exponent is shared, with a quantitative remainder bound.

The word “iff” is licensed only relative to the complete T1 bimeasure criterion. It is not licensed for the scalar `μ̂_N^resp` unless its sufficiency is separately proved.

### T4 — native diagnostic

Construct from the native training/pilot experiment one statistic estimating the T1 criterion, and prove its consistency/rate under the same joint limit. This is not implied by T1 and is audited separately at Gate 3 and Gate 4.

## 4. Corrected quantifiers

The only coherent prospective quantifier order is:

1. Fix a compact parameter subset with aspect ratios bounded away from zero and infinity, tail indices bounded away from integrability/interpolation boundaries, positive leading constants, and explicit second-order slowly varying envelopes.
2. Fix the feature/source/noise family and the optimizer rule `(p_N, clipping, η_N,ρ_N)` without access to its unknown target exponent.
3. Fix one joint sequence `(n_N,N,D_N,T_N)` and, for compute claims, one charged cost sequence `C_N`.
4. Draw the training/random-feature design and noise.
5. Establish probability or expectation mode explicitly; almost-sure, high-probability, and expected-risk statements are not interchangeable.
6. Compare a fixed optimizer pair pointwise in the family parameters. Any uniform statement needs constants uniform over the compact class.

The Program does not quantify over arbitrary neural networks, arbitrary positive-definite matrices, hidden LLM pipelines, arbitrary slowly varying functions, or post-hoc schedules.

## 5. Dimensional and semantic corrections registered

| Generated phrase | Correction |
|---|---|
| `u_j^Ty` for unspecified eigenvectors of `F^TF/n` | use left singular vectors in `R^n`, or equivalently right vectors applied to the gradient; select the normalized response measure |
| `λ_j|u_j^Ty|²` | this is gradient energy after division by `n`; it is not the selected loss measure |
| preconditioner “does not commute” | `p_N(H_N)` commutes with `H_N`; noncommutation is with `Σ_N` or a declared population source operator |
| width exponent | separate fixed-step, joint width–time, fixed-width time, and charged-compute asymptotics |
| natural gradient | separate exact inverse/direct solve from a finite-iteration approximate spectral filter and charge construction/solve cost |
| two-term risk decomposition | replace by an exact bimeasure expansion and prove when approximation/statistical/optimization/cross terms reduce to a sharp lattice |
| low-edge index of a finite empirical measure | define a triangular-array/limiting-measure regime and a shrinking edge window |
| fitted log–log exponent | call it a finite-window estimator until a remainder theorem connects it to an asymptotic exponent |

## 6. Gate-0 kill test

The dimensional defect is not terminal because it admits one native scalar repair and one exact population-risk representation without changing the declared ML problem or central source/resolvent bridge. However, the repair removes the scalar-sufficiency shortcut. If a later audit shows that T1 requires both a new noncommuting deterministic-equivalent theorem and an independent identification theorem for its bimeasure criterion, the Program fails the frozen one-bridge rule.

**Disposition:** `PROCEED TO GATE 1`. No truth, feasibility, or novelty credit is awarded.

