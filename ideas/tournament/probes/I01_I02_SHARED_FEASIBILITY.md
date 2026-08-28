# I01/I02 Shared Exact-Fork Feasibility Audit

## 1. Scope and Evidence Status

This audit applies the frozen Phase 3A protocol to three explicit low-dimensional
families. It is a constraint audit, not a theorem proof and not an experiment.

All calculations below are **EXACT SYMBOLIC RESULTS**. No grid, floating-point
solver, continuous optimizer, or unproved finite enumeration is used. The audit
therefore creates no `COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT`: every
attempt has a certified broken constraint.

## 2. Residual Conventions

For a candidate family indexed by `j` and a claimed covered optimum `pi_j^*`, the
following raw residuals are reported.

1. **Optimality residual**
   
   `R_opt = max_j [V_j^* - V_j^{pi_j^*}]`.
   
   Feasibility requires `R_opt=0`.
2. **Coverage residual**
   
   For `m_{j,h}=E_{M_j,pi_j^*}[phi_h]` and
   `S_h=range(Sigma_h)`,
   
   `R_cov = max_{j,h} ||(I-Pi_{S_h})m_{j,h}||_2`.
   
   Feasibility requires `R_cov=0` and the separately reported
   `C_{D,pi_j^*}=O(1)`. Under the anchor inverse convention, a nonzero range
   residual makes coverage infinite; a Moore–Penrose value that silently drops
   the null component is not accepted as finite coverage.
3. **IBE residual**
   
   Let `E_IBE` be twice the smallest uniform Bellman approximation error in the
   displayed baseline inequality, maximized over stages. A declared instance
   with parameter `epsilon_BE` requires `E_IBE <= epsilon_BE`. We report both
   `E_IBE` and `max(E_IBE-epsilon_BE,0)`.
4. **Observational-distance residual**
   
   `R_obs` is total variation distance between the entire infinite-repetition
   offline tuple laws. Feasibility requires `R_obs=0`.
5. **Value-separation residual**
   
   `G = inf_q max_j [V_j^* - V_j^q]`, or the Yao/Bayes analogue stated for the
   family. A target `g_tar` requires `R_sep=g_tar-G <= 0`. We report `G` and
   `R_sep`, not merely a Boolean.
6. **Scaling**
   
   The report lists `d`, `H`, and `|A|` and whether any depends on
   `epsilon_BE`.

Reward-bound, stochastic-kernel, and anchor-data residuals are also listed. All
examples use rational parameters when `gamma` and `rho` are rational; the
symbolic identities hold for their full displayed intervals.

## 3. A Reusable Exact Obstruction: Cross-Optimality Rectangle

For two models with common dynamics and linear rewards `theta_+` and `theta_-`,
let `m_+` and `m_-` be the feature occupancies of policies optimal in their
respective models. Optimality gives

`theta_+^T(m_+-m_-) >= 0` and
`theta_-^T(m_+-m_-) <= 0`.

Hence the **cross-optimality rectangle**

`R_x = [V_+^{pi_+}-V_+^{pi_-}]
       +[V_-^{pi_-}-V_-^{pi_+}]
     = (theta_+-theta_-)^T(m_+-m_-) >= 0`.

If infinite data identify reward parameters on `S_D`, observational equivalence
places `theta_+-theta_-` in `S_D^perp`. If both optimal means lie in `S_D`, then
`R_x=0`; both nonnegative cross-gaps are zero and the two policies are
cross-optimal. This exact result rules out reward-only two-model hardness of the
required form. It does not cover hidden transition differences, multiple models
without a common optimal policy, or approximate Bellman maps.

The natural I01 proof object suggested by the audit is the Bellman analogue of
this rectangle:

`R_x(M,M') = [V_M^*-V_M^{pi_{M'}}]
             +[V_{M'}^*-V_{M'}^{pi_M}]`.

The decisive first proof obligation is to show that data indistinguishability,
uniform IBE, and coverage of the two optimal means imply
`R_x(M,M') <= poly(B,d,H)(H+C) epsilon_BE` without policy completeness. This is
not a definition of final regret: it is a four-value, two-model certificate
defined before selecting the learner's output.

## 4. Family A — Paired Latent States and Opposite Feature Directions

### 4.1 Construction

Let `H=2`, `d=2`, and actions at stage 2 be `a in {-1,0,+1}`. Stage 1 has one
action and moves with probability `1/2` to contexts `c in {-1,+1}`. Write
`z_c=c`, `u=e_1`, and `v=e_2`. Define

`phi_2(c,a)=v+z_c a u`, `phi_1(x_1,a_0)=v`.

Model `M_b`, `b in {-1,+1}`, has zero first-stage reward and exact linear
second-stage reward parameter `theta_{2,b}^r=b gamma u+(1/2)v`, with
`0<gamma<=1/2`. The offline data contain the stage-1 tuple and stage-2 tuples
only at `a=0`, so the stage-2 data span is `span(v)` and all observed rewards are
`1/2`. Counts at both stages are fixed positive fractions of `n`.

For every backup parameter `theta=(theta_1,theta_2)`,

`max_a <phi_2(c,a),theta> = theta_2+|theta_1|`,

independent of `c`; the stage-1 backup is exactly linear in `v`. Thus the family
has zero IBE.

### 4.2 Locally optimal variant

In `M_b`, the unique nonzero-reward optimum selects `a=b z_c`. Its selected
feature is `v+b u` in both contexts, so `m_{b,2}=v+b u`.

| Constraint | Exact residual/certificate |
|---|---|
| Bounded reward | maximum violation `0` for `gamma<=1/2` |
| Valid kernel | row-sum/nonnegativity residual `0` |
| Anchor data | support/measurability residual `0` |
| Optimality | `R_opt=0` |
| Coverage | `R_cov=1`; `m_{b,2}` is not in `span(v)`, so `C_{D,pi_b^*}=infinity` |
| Uniform IBE | `E_IBE=0`; excess over any `epsilon_BE>=0` is `0` |
| Observational distance | `R_obs=0` for every `n`, including infinite repetition |
| Value separation | under uniform `b`, every data-measurable common policy has Bayes regret `G=gamma`; for target `g_tar=gamma`, `R_sep=0` |
| Scaling | `H=2`, `d=2`, `|A|=3`, all independent of `epsilon_BE` |

**First broken constraint: coverage.**

### 4.3 Mean-cancelled forced variant

Forcing `a=b` in both contexts gives mean feature `v` and constant coverage, but
in context `c=-1` it receives reward `-gamma` instead of `+gamma`. Since that
context has probability `1/2`, the claimed comparator loses `gamma` globally.

| Constraint | Exact residual/certificate |
|---|---|
| Bounded reward | maximum violation `0` |
| Valid kernel | residual `0` |
| Anchor data | residual `0` |
| Optimality | `R_opt=gamma` |
| Coverage | `R_cov=0`; coefficient is a fixed count-ratio constant |
| Uniform IBE | `E_IBE=0` |
| Observational distance | `R_obs=0` |
| Value separation | the true-optimum family still has `G=gamma`; the forced covered policy is not the comparator required by I02 |
| Scaling | `H=2`, `d=2`, `|A|=3`, constant |

**First broken constraint: global optimality.**

### 4.4 Interpretation

Opposite *available* feature directions do not make the optimal selected
directions cancel: maximizing the common hidden reward parameter aligns both
selected directions with that parameter. Exact mean cancellation instead forces
one branch to take the wrong action. This is the explicit terminal-reward case
of the cross-optimality rectangle.

## 5. Family B — Initial-Branch Mixture Cancellation

### 5.1 Construction

Let `H=3`, `d=2`, and stage 1 move uniformly to observed contexts
`c in {-1,+1}`. Stage-2 actions are `a in {-1,0,+1}` with

`phi_2(c,a)=v+a u`.

At stage 3 there are terminal states `y_+` and `y_-`, one action, and features
`phi_3(y_s)=v+s u`. The exact terminal reward parameter is
`theta_3^r=(1/2)u+(1/2)v`, giving rewards 1 and 0. For `0<rho<=1`, model `M_b`
has, for `a=+/-1`,

`P_b(y_+ | c,a) = [1+rho b c a]/2`,

and for `a=0`, `P_b(y_+ | c,0)=1/2`. Stage-2 rewards are zero.

The data use only the safe action `a=0` at stage 2, balanced terminal tuples at
`y_+` and `y_-`, and the common stage-1 transition. Thus the two complete
offline laws are identical. The optimal action is `a=b c`; its stage-2 mean is
`v`, and its stage-3 mean is `v+rho u`. Safe-action data cover the former;
balanced terminal data give full-rank covariance for the latter. All coverage
coefficients are bounded by fixed count-ratio constants.

### 5.2 Exact uniform-IBE calculation

For a stage-3 parameter `theta=(theta_1,theta_2)`, the stage-2 backup equals

`theta_2 + rho b c a theta_1`.

Any linear prediction from `phi_2(c,a)=v+a u` has the form `w_2+w_1 a` and cannot
represent the sign change in the slope between `c=+1` and `c=-1`. Symmetry gives

`inf_{w_1,w_2} sup_{c,a} |w_2+w_1 a-(theta_2+rho b c a theta_1)|
 = rho |theta_1|`.

The parameter box contains `theta_1=1, theta_2=0`, so the smallest raw uniform
error is exactly `rho`. Under the baseline convention this means
`E_IBE=2 rho`.

The optimal action improves expected terminal reward over the data-covered safe
action by `rho/2`. Under uniform hidden bit `b`, every common data-measurable
policy has average reward `1/2`, while the optimum has `(1+rho)/2`; hence
`G=rho/2`.

| Constraint | Exact residual/certificate |
|---|---|
| Bounded reward | maximum violation `0` |
| Valid kernel | residual `0` for `0<rho<=1` |
| Anchor data | residual `0`; all sampled conditional laws agree |
| Optimality | `R_opt=0` for `a=bc` |
| Coverage | `R_cov=0`; `C_{D,pi_b^*}=O(1)` with fixed stage-count ratios |
| Uniform IBE | `E_IBE=2rho`; declared-parameter excess is `max(2rho-epsilon_BE,0)` |
| Observational distance | `R_obs=0` for infinite repetitions |
| Value separation | `G=rho/2`; for `g_tar=c sqrt(epsilon_BE)`, `R_sep=c sqrt(epsilon_BE)-rho/2` |
| Scaling | `H=3`, `d=2`, `|A|=3`, constant |

To satisfy low IBE one must take `rho<=epsilon_BE/2`, which forces
`G<=epsilon_BE/4`. To obtain `G=c sqrt(epsilon_BE)`, one needs
`rho>=2c sqrt(epsilon_BE)`, giving IBE excess at least
`4c sqrt(epsilon_BE)-epsilon_BE>0` for sufficiently small `epsilon_BE`.

**First broken constraint at square-root separation: uniform IBE.**

### 5.3 Interpretation

Mixture cancellation does make the optimal stage-2 mean covered. But the hidden
context-action checkerboard is exactly a Bellman-backup component outside the
known feature span. Uniform IBE measures that component over the full parameter
box, not only under the true reward; its amplitude therefore caps the obtainable
regret linearly.

## 6. Family C — Stagewise Cancellation

### 6.1 Construction

Let `H=3`, `d=2`; stages 2 and 3 each have actions
`a in {-1,0,+1}` and feature `phi_h(x_h,a)=v+a u`. Transitions are fixed and
action independent. For `0<gamma<=1/4`, model `M_b` has exact linear rewards

`r_{2,b}(a)=1/4+b gamma a`, and
`r_{3,b}(a)=1/4-b gamma a`.

All data at stages 2 and 3 use `a=0`, so their spans are both `span(v)`, observed
rewards are `1/4`, and the two infinite-sample laws agree. The stage-2 optimum is
`a=b`; the stage-3 optimum is `a=-b`. Hence

`m_{b,2}=v+b u`, `m_{b,3}=v-b u`,

and the *cross-stage sum* is `2v`. The displayed constants keep rewards and
backups inside the anchor bounded range, and rewards/backups are exactly linear,
so `E_IBE=0`.

### 6.2 Residual table

| Constraint | Exact residual/certificate |
|---|---|
| Bounded reward | maximum violation `0` for `0<gamma<=1/4` |
| Valid kernel | residual `0` |
| Anchor data | residual `0` |
| Optimality | `R_opt=0` |
| Coverage | stage residuals are `||(I-Pi_{S_2})m_{b,2}||=1` and `||(I-Pi_{S_3})m_{b,3}||=1`; thus `R_cov=1` and `C=infinity` |
| Uniform IBE | `E_IBE=0` |
| Observational distance | `R_obs=0` |
| Value separation | under uniform `b`, common-policy Bayes regret is `G=2gamma`; for target `g_tar=2gamma`, `R_sep=0` |
| Scaling | `H=3`, `d=2`, `|A|=3`, constant |

**First broken constraint: stagewise coverage.**

### 6.3 Interpretation

The anchor coefficient is a sum of stagewise inverse-covariance norms. It does
not project the sum of occupancies across stages. Therefore `+u` at one stage and
`-u` at another never cancel for coverage. Repairing this example requires
within-stage context cancellation, which returns to Family B's uniform-IBE
obstruction rather than creating a fourth independent mechanism.

## 7. Cross-Family Constraint Matrix

| Family | Optimality | Coverage | IBE | Observation | Separation | First broken constraint |
|---|---:|---:|---:|---:|---:|---|
| A, true local optimum | 0 | range residual 1 | 0 | 0 | `gamma` | coverage |
| A, forced mean cancellation | `gamma` | 0, constant `C` | 0 | 0 | true family `gamma` | optimality |
| B, branch mixture | 0 | 0, constant `C` | `2rho` | 0 | `rho/2` | IBE at square-root target |
| C, cross-stage sum cancellation | 0 | stage residual 1 | 0 | 0 | `2gamma` | coverage |

Every dimension, horizon, and action count is constant. No program failure,
timeout, or absence of a found point is used as a mathematical conclusion.

## 8. Why No Enumerator Was Implemented

The three preregistered family attempts are decided by exact algebra. An
enumerator over rational coordinates would not cover the continuous family of
features, transition probabilities, backup parameters, or
`epsilon_BE -> 0` scalings. No finite vertex/cell theorem was available that
would make such an enumeration exact. A grid would therefore add only heuristic
evidence and cannot alter a frozen fatal gate.

The code-necessity gate is `NO`: no code or solver is authorized. Consequently
the test-first requirement is not triggered; this is recorded in the validation
README rather than satisfied with meaningless placeholder code.

## 9. I01 Verdict Evidence

No audited family is a counterexample to I01. This is not a proof. The search
scope excludes different transition geometries, larger state constructions,
and a general continuous confidence-set analysis.

The positive structural output is the cross-model optimality rectangle. Family A
makes it zero when reward ambiguity is data-null but both optimal means are
covered. Family B makes its transition analogue proportional to the exact
uniform IBE residual; Family C shows why stagewise coverage is essential. This
is a concrete, noncircular candidate certificate and a precise first proof
obligation, not merely “optimality may help.”

**Probe recommendation under the frozen gates:** eligible for
`ADVANCE TO FINAL TOURNAMENT`, subject to the targeted collision/reviewer audit
and the common ICLR gates. The remaining decisive unknown is whether the
cross-model rectangle admits an `O(C epsilon_BE)` bound and a polynomial-time
data-defined separation procedure without Bellman completeness.

## 10. I02 Verdict Evidence

All three specified mechanisms fail before producing a candidate:

- paired local optimality aligns rather than cancels the hidden reward direction;
- branch cancellation pays the hidden checkerboard amplitude directly in
  uniform IBE, limiting regret to linear order;
- cross-stage cancellation is invalid under the stagewise coverage definition.

These are exact exclusions of the named mechanisms, not a general impossibility
theorem. The frozen I02 `KILL` gate therefore does not fire. But no fourth
structurally distinct repair or certified candidate remains, so the frozen park
gate does fire.

**Terminal recommendation:** `DEMOTE / PARK`.

## 11. Targeted Reviewer/Collision Position for the Fork

- Closest theorem remains the anchor's arbitrary-comparator upper and nonoptimal
  lower. Neither supplies the cross-model rectangle lemma or a globally optimal
  hard family.
- I01's material difference is optimality-aware linear robustness under unchanged
  mean coverage; it passes the minimum bar only if the rectangle bound is general
  and algorithmic, not an analysis of these three gadgets.
- I02 currently has no paper story beyond unsuccessful gadget search. Its reverse
  evidence is useful, but usefulness of failure is not advancement.
- Strongest Reviewer 2 objection to I01: the rectangle is exact only for
  reward-only ambiguity and may fail for policy-dependent transitions; an
  information-theoretic robust selector may also be computationally intractable.
