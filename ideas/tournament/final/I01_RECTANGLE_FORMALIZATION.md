# G07-I01 Rectangle Formalization

## 1. Status and Population Scope

This file separates population structure from finite-sample statistics.
Everything labelled candidate is **SPECULATIVE — NOT PROVED**.  The exact
reward-only identity from Phase 3A is used only as a common-dynamics base case.

For a population experiment, fix a common measurable state domain
`X_1,...,X_H`, finite action set `A`, initial state/distribution, known feature
maps `phi_h`, the data-collection design rule, and its infinite observation
signature `O`.  The signature contains:

1. the exact conditional reward and next-state law at every `(h,x,a)` queried
   infinitely often by the design;
2. the complete law of the adaptive tuple stream, so two models must also agree
   on any history-dependent choice induced through previous observations;
3. the population design covariance
   `Gamma_h = lim_N N^{-1} sum_{i<=N:h_i=h} phi_i phi_i^T`, when the limit
   exists, including its range and eigenvalue scale.

For a fixed repeated deterministic design this reduces to equality of rewards
and transition kernels on its support.  Arbitrary finite adaptive datasets do
not have a unique population limit; a finite-sample lift must therefore work
directly with martingale confidence statements rather than silently treating
every observed pair as infinitely repeated.

## 2. Compatibility Classes

Define the **data-compatible outer class** `K(O,epsilon_BE)` to contain every
finite-horizon MDP `M` on the common domain satisfying all of:

1. the same `H,A,phi` and reward/feature/parameter bounds `B`;
2. exact linear rewards `r_{M,h}(x,a)=<phi_h(x,a),theta^r_{M,h}>`;
3. the same infinite tuple law `O`—equivalently, the same conditional laws on
   every population-observed pair and the same adaptive history law;
4. arbitrary valid reward/transition changes off population support, subject to
   Items 1, 2, and 5;
5. model-specific maps `T_{M,h}:B_{h+1}->B_h` satisfying the anchor uniform IBE
   inequality with error at most `epsilon_BE/2` for **every** continuation
   parameter and every state-action pair.

The IBE maps need not be common or observable.  Compatibility constrains the
induced tuple law, not the maps.

For a policy `pi`, define model-relative feature means and coverage by

`m_{M,pi,h}=E_{M,pi}[phi_h(x_h,a_h)]`,

`C_{O,M,pi}=sum_h ||m_{M,pi,h}||_{Gamma_h^dagger}`,

with value `infinity` whenever `m_{M,pi,h}` has a component outside
`range(Gamma_h)`.  This is the population normalization of the anchor
coefficient; coverage is always computed using the policy occupancy in the
**same model M**, never in the true-but-unknown model for all candidates.

Define

`Opt_C(M)={pi: V_M^pi=V_M^* and C_{O,M,pi}<=C}`

and the **promised possible-true-model class**

`K_C(O,epsilon_BE)={M in K(O,epsilon_BE): Opt_C(M) is nonempty}`.

The true theorem promises only that the actual model lies in `K_C`; it does not
make all members of the outer class promised models.  Restricting robust
reasoning to `K_C` is logically legitimate because these are precisely the
models that could be true under the theorem.  It is not algorithmically free:
membership requires solving an unknown MDP and evaluating its occupancy.

## 3. Rectangle Quantifiers and Ties

For `pi in Opt_C(M)` and `pi' in Opt_C(M')`, define

`R_x(M,M';pi,pi') = [V_M^*-V_M^{pi'}] + [V_M'^*-V_M'^pi]`.

Both terms are nonnegative.  Cross-model coverage of `pi'` in `M` or `pi` in
`M'` is neither assumed nor implied.

Three quantifier choices are materially different:

1. **Universal-optimum diameter** takes a supremum over every covered optimum.
   It is unnecessarily sensitive to model-specific harmless ties.
2. **Pairwise-existential diameter** takes an infimum separately for each model
   pair.  It cannot coordinate choices across three or more models.  An exact
   abstract example has optimal-policy sets `{a,b}`, `{b,c}`, and `{c,a}`:
   every pair intersects, but no common policy is optimal in all three models.
3. **Coherent-selection diameter** chooses one covered optimum per model once
   and then controls all pairs.  This is the weakest pairwise formulation that
   supports a global selector without requiring every harmless tie to work.

Let `S_C` be all selection maps `s` with `s(M) in Opt_C(M)` for every
`M in K_C`, and define

`rho_x(O,C,epsilon_BE)
 = inf_{s in S_C} sup_{M,M' in K_C}
   R_x(M,M';s(M),s(M'))`.

This definition handles nonunique optima without assuming an externally given
tie-breaking rule.  It is a robust decision-diameter object, not an observable
statistic and not yet an algorithm.

## 4. Candidate Population Lemma

> **SPECULATIVE — NOT PROVED (Coherent Optimality-Rectangle Lemma).**  There is
> a universal constant `c_0` such that, for every population signature `O`,
> every `0<=epsilon_BE<=1`, and every nonempty promised class
> `K_C(O,epsilon_BE)` satisfying the frozen bounds,
> 
> `rho_x(O,C,epsilon_BE)
>  <= c_0 B d^(3/2) H (H+C) epsilon_BE`.
> 
> The infimum may be interpreted with arbitrary `eta>0` slack when selection
> maps or optima are not attained.  The bound quantifies over all compatible
> transition kernels, model-specific IBE maps, and model-dependent optimal
> occupancies.  It assumes neither a common optimal policy nor cross-model
> coverage.

The `d^(3/2)` factor reflects the anchor's current feature/spanner scale; the
target structural dependence is linear in the unsquared IBE, linear in the
coverage sum, and at most quadratic in horizon.  Constants and dimension
dependence are not claimed sharp.  Any proof requiring higher-than-linear `C`,
superquadratic `H`, or a stronger coverage norm must be rechecked against the
frozen paper bar.

The lemma is falsifiable: a promised compatible class with
`rho_x/epsilon_BE` diverging while `B,d,H,C` remain fixed refutes it.  The
reward-only result establishes only `rho_x=0` for its much narrower
common-dynamics null-reward-difference geometry.

## 5. Exact Robust-Selector Conversion

Assume a selection map `s` satisfies

`sup_{M,M' in K_C} R_x(M,M';s(M),s(M')) <= delta`.

Fix any reference `M_0 in K_C` and output `pi_0=s(M_0)`.  For every
`M in K_C`, nonnegativity gives the exact inequality

`V_M^*-V_M^{pi_0}
 <= R_x(M,M_0;s(M),s(M_0))
 <= delta`.

Therefore

`inf_pi sup_{M in K_C}(V_M^*-V_M^pi) <= rho_x`.

No common optimum is needed.  This proves that a **globally coherent** rectangle
bound is sufficient for existence of one robust policy.  It does not show how
to compute `s`, choose a represented `M_0`, or test `M_0 in K_C`.

Pairwise-existential bounds do not imply this conversion.  Universal bounds do,
but are stronger than necessary and can be broken by irrelevant tie choices.

## 6. Candidate Selector Implementations

Three population choices are logically possible:

1. **Candidate-model optimum:** choose a represented `M_0` and its coherent
   optimum `s(M_0)`.  Requires constructing both the model and the global
   selection map.
2. **Direct minimax policy:** solve
   `argmin_pi sup_{M in K_C}(V_M^*-V_M^pi)`.  This bypasses the reference model
   but requires optimizing values over the entire compatible class.
3. **Variational inequality:** find a policy/occupancy whose worst compatible
   Bellman optimality gap is at most `delta`.  This requires a data-defined
   feasible policy/occupancy set and a separation oracle.

The rectangle lemma supplies only an existence radius.  None of these three
choices is a tuple-only polynomial algorithm without additional work.

## 7. Ten-Point Quantifier Audit

| PI attack | Finding and repair |
|---|---|
| True model covered optimum does not imply every compatible model has one | Confirmed. Separate outer `K` from promised `K_C`; never optimize over `K` as if the promise were universal. |
| Separate existence does not coordinate optima | Confirmed. Replace pairwise infima by one global selection map `s`. This makes the lemma substantially stronger. |
| Own-model coverage does not transfer across models | Confirmed. Cross coverage is not assumed; any proof using it is invalid. |
| Mean coverage misses conditional actions | Confirmed and unresolved; retained as a direct attack on the candidate lemma. |
| State visitation changes with the model | Confirmed; all means and values are model indexed. |
| Transition ambiguity breaks reward inner product | Confirmed; reward-only algebra is not used as a transition proof. |
| Pairwise smallness need not give a global selector | Confirmed for pairwise-existential quantifiers; coherent selection yields the exact conversion above. |
| Confidence membership may be undecidable | Confirmed as an algorithmic, not population, obstruction. |
| Certificate may need unobserved occupancy | Confirmed; no occupancy is declared observable. |
| Polynomial time may hide state/model/planning access | Confirmed; finite input and oracle requirements are deferred to the algorithm audit and cannot be waived. |

## 8. Formalization Verdict

The population statement can be made **logically coherent**, but only after two
material corrections to the Phase 3A shorthand:

1. restrict the ambiguity set to model-relative promised models `K_C`, whose
   membership is not learner-observable; and
2. replace arbitrary/pairwise choices of optima by a globally coherent
   selection map.

The exact selector inequality then holds.  However, the candidate lemma now
bounds a robust optimal-decision diameter and is much closer to the desired
robust decision conclusion than the reward-only identity suggested.  Its
transition content remains wholly unproved, and its coherent selection is not
computable from the tuple input as currently defined.

## 9. Finite-Sample Lift Required Later

Only if the population lemma and algorithmic representation survive would a
finite-sample theorem need:

1. an adaptive-martingale confidence object for observed rewards and
   expectations of `max_a <phi_{h+1}(x',a),theta>` uniformly over the full
   continuation-parameter set;
2. a data-defined outer approximation that contains the true promised model
   with probability `1-delta` without assuming a finite model/state list;
3. an anti-overexpansion argument showing that spurious non-promised candidates
   do not destroy the selector;
4. uniform concentration compatible with feature-mean coverage and the target
   `sqrt(d/n)` statistical term;
5. a polynomial membership/separation implementation.

No finite-sample claim is proved or used to resolve the population obstruction
in this round.
