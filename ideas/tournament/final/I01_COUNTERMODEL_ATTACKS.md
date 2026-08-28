# G07-I01 Transition-Ambiguity Countermodel Attacks

## 1. Evidence Status

The eight required attack classes are analyzed with exact algebra.  No grid,
floating solver, or unproved enumeration is used.  The main family below is a
complete **linear-in-IBE** transition-ambiguity witness; it is not a
square-root counterexample.  A second family achieves zero IBE and strong
ambiguity but fails optimal-policy coverage.

No construction is labelled `COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT`.

## 2. Master Family `T_gamma`: Covered Optimal Means, Hidden Transitions

Fix rational `0<gamma<=1/2`, `H=3`, `d=2`, actions
`A={-1,0,+1}`, and orthonormal basis `u,v`.  Set

`alpha=1/(1+gamma)`, `beta=(1+gamma)/2`.

### States and features

- Stage 1: one root and one action, feature `v`; it moves uniformly to observed
  contexts `c in {-1,+1}`.
- Stage 2:
  - `phi_2(c,+/-1)=v`;
  - `phi_2(c,0)=alpha v`.
- Stage 3: one-action states with
  - `phi_3(y_+)=v+gamma u`,
  - `phi_3(y_-)=v-gamma u`,
  - `phi_3(y_0)=alpha v`,
  - `phi_3(z_u)=u`, `phi_3(z_v)=v`.
  The last two states are unreachable but belong to the known feature domain;
  they keep the full continuation-parameter box bounded in both coordinates.

Rewards at stages 1--2 are zero.  The common exact-linear terminal reward
parameter is

`theta_3^r = beta v - (1/2)u`,

so

`r(y_+)=1/2`, `r(y_-)=1/2+gamma`, `r(y_0)=1/2`,
`r(z_u)=-1/2`, and `r(z_v)=beta`.

### Model-dependent transitions

Models are indexed by `b in {-1,+1}`.  At stage 2:

- action `0` always transitions to `y_0`;
- at `c=+1`, either nonzero action transitions to `y_+`;
- at `c=-1`, action `-b` transitions to `y_-`, while action `b`
  transitions to `y_+`.

The offline design observes the root transition, queries only action `0` in
both contexts, and samples `y_0` at stage 3.  Its stage-2 and stage-3 covariance
ranges are both `span(v)`.  The complete infinite tuple law is independent of
`b`.

### Optimality and coverage

Let `pi_b(c)=bc`.  At `c=-1` it uniquely selects action `-b` and receives
`1/2+gamma`; at `c=+1` every action has value `1/2`.  Therefore `pi_b` is
globally optimal with

`V_{M_b}^*=1/2+gamma/2`.

Its stage-2 mean is `v`, and its terminal mean is

`[(v+gamma u)+(v-gamma u)]/2=v`.

Together with the root mean `v`, all means lie in the data covariance ranges.
Because `alpha>=2/3` and stage-count ratios are fixed,
`C_{O,M_b,pi_b}=O(1)` independently of `gamma`.

### Exact uniform IBE

For continuation parameter `theta=theta_u u+theta_v v`, the safe stage-2
backup is `alpha theta_v`; nonzero-action backups include both
`theta_v+gamma theta_u` and `theta_v-gamma theta_u`.  Since nonzero actions all
have feature `v`, the map using coefficient `theta_v` has maximum raw error
`gamma|theta_u|`.  The domain states `z_u,z_v` enforce
`|theta_u|,|theta_v|<=1`, and `theta=u` attains the bound.  Hence the exact
minimum raw uniform error is `gamma`, so the anchor-convention parameter is

`E_IBE=2gamma`.

The stage-1 backup is represented exactly because the feature maximum at either
context is `max{theta_v,alpha theta_v}`, independent of `b` and `c`.

### Cross rectangle and common-policy regret

In `M_b`, policy `pi_{-b}` reaches `y_+` in both contexts and has value `1/2`,
so each directed cross gap is `gamma/2` and

`R_x(M_+,M_-;pi_+,pi_-)=gamma=E_IBE/2`.

For any common randomized policy, only its action at `c=-1` matters.  If its
probabilities on `+1,-1` are `q_+,q_-`, the two model regrets are
`(gamma/2)(1-q_+)` and `(gamma/2)(1-q_-)` in some order.  Since
`q_++q_-<=1`, the exact minimax regret is attained at
`q_+=q_-=1/2` and equals

`G_common=gamma/4=E_IBE/8`.

Thus `T_gamma` passes the frozen promise but gives only linear separation.

## 3. Attack 1 — Common Rewards, Different Unobserved Transitions

**Construction:** `T_gamma`; both models have identical rewards and differ only
in the unqueried nonzero-action transition at `c=-1`.

| Constraint | Exact result |
|---|---|
| Optimality | `pi_b` globally optimal; residual `0` |
| Coverage | range residual `0`; `C=O(1)` |
| Uniform IBE | `E_IBE=2gamma` exactly |
| Observational equivalence | total variation `0` for the infinite tuple law |
| Cross rectangle | `gamma` |
| Common-policy minimax regret | `gamma/4` |
| Scaling | `H=3,d=2,|A|=3`, constant |
| First failed target | square-root separation: regret is `E_IBE/8` |

**Conclusion:** transition ambiguity survives all baseline constraints, but the
smallest explicit family charges it linearly in uniform IBE.

## 4. Attack 2 — Same Observed Laws, Different Off-Support Next States

**Construction:** view `T_gamma` through the population support.  Every queried
stage-2 action `0` transitions to `y_0` in both models; the entire discrepancy
is the off-support distribution of action `+/-1` at `c=-1`.

| Constraint | Exact result |
|---|---|
| Optimality | residual `0` |
| Coverage | residual `0`, constant coefficient |
| Uniform IBE | `2gamma` |
| Observation | all observed conditional laws identical; `R_obs=0` |
| Rectangle/minimax | `gamma` / `gamma/4` |
| First failed target | off-support value ambiguity is no larger than linear IBE in this family |

**Conclusion:** equality of observed kernels alone does not align optimal
policies.  It also does not yield a square-root witness here.

## 5. Attack 3 — Model-Dependent Optimal Occupancies

**Construction:** in `T_gamma`, the optimal action at `c=-1` is `-b`; hence the
raw state-action occupancy differs across compatible models even though its
stagewise feature means coincide.

| Constraint | Exact result |
|---|---|
| Optimality/coverage | both pass |
| Uniform IBE/observation | `2gamma` / `0` |
| Own optimal feature means | both equal `v` at stages 2 and 3 |
| Raw optimal occupancy | model dependent at `(c=-1,a=-b)` |
| Rectangle/minimax | `gamma` / `gamma/4` |
| First failed target | feature-mean equality does not identify conditional optimal actions; no superlinear amplification obtained |

**Conclusion:** own covered means cannot be substituted for common occupancy in
a proof.  The exact value effect remains linear in this construction.

## 6. Attack 4 — Within-Stage Feature-Mean Cancellation

**Construction:** the terminal directions `+gamma u` and `-gamma u` cancel
within stage 3 under `pi_b`, while the policy's hidden action at `c=-1` remains
model dependent.

| Constraint | Exact result |
|---|---|
| Optimality | residual `0` |
| Within-stage coverage | terminal mean exactly `v`; residual `0` |
| Uniform IBE | `2gamma` |
| Observation | `0` |
| Rectangle/minimax | `gamma` / `gamma/4` |
| First failed target | cancellation succeeds, but uniform IBE measures the conditional transition spread at order `gamma` |

**Conclusion:** unlike the Phase 3A reward gadget, transition cancellation can
coexist with optimality and coverage.  Uniform IBE still caps the resulting
decision ambiguity linearly in this constant-size family.

## 7. Attack 5 — Multiple Optima, Only Some Covered

**Construction:** in `T_gamma`, every action is optimal at `c=+1`. Choosing a
nonzero action there yields terminal `y_+` and balances `y_-` from `c=-1`, so
the selected optimum is covered. Choosing safe action `0` at `c=+1` is also
optimal but gives terminal mean

`[(alpha v)+(v-gamma u)]/2`,

which has a nonzero data-null component and is uncovered.

| Constraint | Exact result |
|---|---|
| Existence of covered optimum | yes |
| Every optimum covered | no |
| IBE/observation | `2gamma` / `0` |
| Universal-optimum rectangle | can be inflated by an irrelevant tie choice |
| Coherent covered selection | `pi_b` is available |
| First failed assertion | arbitrary optimal-policy tie-breaking preserves coverage |

**Conclusion:** the theorem's existential covered optimum cannot be replaced by
an arbitrary `argmax`.  This is why the formalization uses `Opt_C(M)` and a
coherent selection rather than all optimal policies.

## 8. Attack 6 — Covered Optimum in Every Model, No Common Optimum

**Construction:** `T_gamma`.  At `c=-1`, `M_+` requires action `-1` and `M_-`
requires `+1`; hence no common policy is globally optimal in both.

| Constraint | Exact result |
|---|---|
| Each model has covered optimum | yes, `C=O(1)` |
| Common optimal policy | none |
| Uniform IBE/observation | `2gamma` / `0` |
| Best common near-optimal policy | uniform over `+/-1` at `c=-1` |
| Minimax regret | `gamma/4=E_IBE/8` |
| First failed counterexample target | no common optimum, but a linearly near-optimal common policy exists |

**Conclusion:** a valid selector theorem must produce a near-optimal policy, not
assume a common optimum.  This family supports the exact rectangle-to-selector
conversion at linear scale but proves no general bound.

## 9. Attack 7 — Separately Existing but Unaligned Low-IBE Maps

**Construction:** define a second exact family `U_gamma` on the same contexts
and terminal features.
For nonzero actions set

`phi_2(c,a)=v+c a u`,

and in model `M_b` transition to terminal feature
`v+gamma b c a u`.  The stage-2 Bellman map is exactly

`w_{M_b}(theta)=theta_v v+gamma b theta_u u`,

so `E_IBE=0` in each model, while the maps differ in their data-null `u`
coordinate.  Data query only the common safe action and are identical.

The higher-reward terminal state is obtained by choosing `a=-bc`; its selected
stage-2 feature is `v-bu` in every context, outside `span(v)`.

| Constraint | Exact result |
|---|---|
| Optimality | residual `0` for `a=-bc` |
| Coverage | range residual `1`; `C=infinity` |
| Uniform IBE | `0` exactly, with model-specific unaligned maps |
| Observation | `0` |
| Cross rectangle | `2gamma` |
| Common-policy minimax regret | order `gamma` |
| Scaling | constant `H=3,d=2,A=3` |
| First failed constraint | covered global optimum |

**Conclusion:** separate existence of exact Bellman maps does not align their
data-null coefficients.  Coverage blocks this strongest ambiguity, but no
general argument yet shows that approximate coverage/IBE always yields only a
linear remainder.

## 10. Attack 8 — Cross Policy Enters an Uncovered Region

**Construction:** in `T_gamma`, evaluate `pi_{-b}` inside `M_b`.  It reaches
`y_+` in both contexts, so its stage-3 feature mean is

`v+gamma u`,

outside the data range `span(v)`.  Therefore
`C_{O,M_b,pi_{-b}}=infinity`, even though `pi_{-b}` is covered and optimal in
its own model `M_{-b}`.

| Constraint | Exact result |
|---|---|
| Own-model optima | optimal and covered in each model |
| Cross-model coverage | fails; range residual `gamma` |
| Uniform IBE/observation | `2gamma` / `0` |
| Directed cross gap | `gamma/2` |
| Rectangle/minimax | `gamma` / `gamma/4` |
| First failed proof premise | own-model coverage transfers to cross evaluation |

**Conclusion:** any Route-A proof integrating a `Q*` action gap under the cross
occupancy cannot invoke the frozen coverage coefficient.  The example does not
refute a different one-sided cancellation argument because its final gap is
linear.

## 11. Constraint Matrix

| Attack | Optimality | Own coverage | IBE | Obs. | Rectangle | Minimax | First failure |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 common reward/different transition | 0 | 0 | `2gamma` | 0 | `gamma` | `gamma/4` | no square-root scaling |
| 2 off-support next state | 0 | 0 | `2gamma` | 0 | `gamma` | `gamma/4` | no square-root scaling |
| 3 model-dependent occupancy | 0 | 0 | `2gamma` | 0 | `gamma` | `gamma/4` | raw occupancy not identified |
| 4 within-stage cancellation | 0 | 0 | `2gamma` | 0 | `gamma` | `gamma/4` | conditional spread paid by IBE |
| 5 partial covered ties | 0 | exists | `2gamma` | 0 | selection-dependent | `gamma/4` | arbitrary tie rule invalid |
| 6 no common optimum | 0 | 0 | `2gamma` | 0 | `gamma` | `gamma/4` | common policy only linearly suboptimal |
| 7 unaligned maps `U_gamma` | 0 | residual 1 | 0 | 0 | `2gamma` | `Theta(gamma)` | coverage |
| 8 cross uncovered | 0 | own 0; cross `gamma` | `2gamma` | 0 | `gamma` | `gamma/4` | cross coverage premise |

## 12. Red-Team Verdict

The red team found no certified square-root counterexample and therefore does
not authorize an I02 pivot.  This non-result is not evidence that I01 is true.

The exact positive information is narrower:

1. a genuinely transition-ambiguous, within-stage-cancelled, covered-optimum
   family exists;
2. in that family, both rectangle and robust common-policy regret are linear in
   uniform IBE;
3. cross coverage and arbitrary tie-breaking definitely fail;
4. zero-IBE unaligned-map ambiguity is possible when optimal coverage fails.

These examples sharpen the missing general lemma but do not supply it.  They
also show why a proof cannot identify optimal conditional actions from covered
means or evaluate a cross policy using the comparator coverage coefficient.

## 13. Why No Enumerator Was Implemented

All stated residuals and extrema follow from two-action minimax algebra and the
full continuation-parameter box, with exact rational values for rational
`gamma`.  A global search over transition kernels, policies, and Bellman maps
has no proved finite vertex/cell reduction.  Rational enumeration or a grid
would therefore be heuristic and could not change any terminal gate.  No code
or solver was authorized.
