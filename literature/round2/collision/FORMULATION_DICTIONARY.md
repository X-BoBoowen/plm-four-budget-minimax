# Phase 1R2.5 Formulation Dictionary

This dictionary fixes the operational language used in the three collision
audits.  It is not an Idea Card and states no novelty or candidate main
theorem.  When a source uses a different object, the corresponding report must
show the mapping rather than reuse the same English word.

## Common comparison rule

Every decisive prior is compared in this exact ten-field schema.  A variable
renaming, specialization, standard reduction, or direct corollary counts as a
collision even if the application narrative differs.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | Explicit mathematical object supplied to the learner/auditor | Source definition | Map every object and index |
| Observable information | Quantities computable from declared input | Source information model | Identify any hidden label or oracle |
| Intervention | Native modification, deletion, or update comparison | Source operation | Match intervention and compensation semantics |
| Quantifiers | Population/model/history/schedule scope and probability | Source quantifiers | Record stronger, weaker, or incomparable scope |
| Assumptions | Structural, statistical, and boundedness conditions | Source assumptions | State implication direction |
| Conclusion | Identifiability, bound, characterization, or impossibility | Source conclusion | State whether direct corollary or residual remains |
| Computational access | Runtime model and permitted oracles | Source algorithm/access | Charge planning, replay, ablation, or full data explicitly |
| Theorem/lemma number | No candidate theorem is asserted in this phase | Exact source locus | Definition/theorem/proposition/protocol/page |
| Residual difference | Smallest statement not supplied by source | Source limitation | Never use only different terminology |
| Why residual matters | Required change in ML understanding or decision | Consequence already supplied | Below-paper-floor residual is a collision/closure |

## R2-G01 — MoE causal-proxy boundary

### ML object

For input-label distribution `P` and `E` experts, a finite top-`k` MoE is

`f_theta(x) = A(g_theta(x), {f_e(x): e in T_theta(x)})`,

where `g_theta(x)` are router scores, `T_theta(x)` is the selected expert set,
and `A` is the declared aggregation rule.  Parameters, router, experts,
aggregation, loss and evaluation sample/distribution are part of the input.

### Routing proxy, importance, and prediction target

A **routing proxy** is a pre-intervention statistic

`q_e = Q_e({g_theta(x), T_theta(x), f_e(x)}_{x in D})`,

such as routing frequency, mean router mass, activation norm, or a declared
geometry score.  It is computable from ordinary forward traces on `D`.

For a fixed, predeclared intervention/compensation rule `rho`, the native
expert-ablation target is

`Delta_e(rho) = E_P[ell(f_theta^{do(-e,rho)}(X),Y) - ell(f_theta(X),Y)]`.

On a finite evaluation set it is exactly evaluable by forward passes with the
declared intervention; it is not learner input when testing proxy prediction.
Calling router mass itself "importance" is forbidden.  **Causal importance**
means `Delta_e(rho)` and is indexed by the compensation rule and evaluation
distribution.

The contemplated prediction target is either (a) uniform calibration error
`max_e |a q_e+c-Delta_e|` for a predeclared calibration family, or (b) ranking
agreement between `(q_e)` and `(Delta_e)` with a predeclared tie rule.  A report
must choose one; post hoc choice of the more favorable target is invalid.

### Intervention and causal control

`do(-e,rho)` disables expert `e` for a named token/layer scope and applies the
fixed rule `rho`: no renormalization, router renormalization over remaining
experts, or fixed fallback expert.  These are different interventions.

A router edit is **causal control** only when a specified intervention `u`
changes a predeclared target functional:

`C(u) = E_P[L(f_theta,Y)-L(f_theta^{do(u)},Y)]`,

with an explicit preservation constraint on non-target behavior.  A changed
route or activation without a target-output contrast is not causal control.

### Redundancy and substitutability

Three non-equivalent candidates are kept distinct:

1. **selection redundancy:** `r_sel = k/E`, directly computable from architecture;
2. **functional substitutability of expert e:**
   `s_e(R) = inf_{rho in R} Delta_e(rho)` for a predeclared finite admissible
   compensation set `R`, evaluable only by interventions;
3. **representation redundancy:** distance from expert `e`'s output vector on
   `D` to the span or convex hull of the remaining expert-output vectors,
   computable from forward traces but not identical to substitutability.

No one of these may silently replace another.  A boundary defined using
`Delta_e` itself is circular if it is claimed to predict `Delta_e`; only
`r_sel` and pre-intervention representation statistics can label a predictive
regime without already observing the target.

### Balancing scope and modularity

**Balancing scope** is the index set over which the training balance statistic
is aggregated—token, microbatch, batch, sequence, dataset window, or global
training stream—together with its loss/control coefficient.  It is verifiable
from the training objective and logging protocol, not from final routing alone.

For this audit **causal modularity** cannot mean semantic coherence.  One
possible finite operational quantity is an intervention cross-effect matrix

`M_{e,j}=E_P[L_j(f^{do(-e,rho)})-L_j(f)]`

for predeclared task/output functionals `L_j`; near block-diagonality under a
fixed normalization is measurable but intervention-expensive.  A semantic
expert label without this or another declared counterfactual is not modularity.

### Complete formulation fields

| Field | Frozen meaning |
|---|---|
| ML object | Explicit finite top-`k` MoE, loss and distribution/evaluation set |
| Observable input | Router traces, expert outputs/activations, architecture, balance protocol |
| Intervention/counterfactual | `do(-e,rho)` or named router edit under fixed compensation |
| Target output | Predeclared proxy calibration/ranking against `Delta_e(rho)` |
| Allowed oracle | Ordinary and ablated forward evaluation of the encoded MoE; no semantic expert oracle |
| Computation model | Finite arithmetic/forward evaluation; low-compute toy model must decide the theory identity |
| Finite decisive object | Matched finite MoEs/distributions with declared `E,k`, balance scope, proxy and ablation |
| Asymptotic variables | If used: `E`, `k/E`, sample size, expert separation/capacity; frontier model size is not required |
| Theorem quantifiers | Uniform/existential scope over a stated MoE/distribution class and all named experts/interventions |
| Success/failure | A noncircular positive/negative boundary versus collapse to a grid, generic identifiability, or empirical audit |
| Practice mapping | When routing summaries may license pruning/interpretability; intervention target must match the practice claim |

## R2-G02 — minimal history for multistage deletion

### Training and counterfactual object

Fix a deterministic update circuit or a randomized circuit with exogenous seed
`xi` included in the history:

`w_t = F_t(w_{t-1}; z_t, xi_t),  t=1,...,T`.

For deletion indices `S`, `w_T^{(-S)}` is obtained by running the declared
counterfactual semantics on the retained ordered sequence with the same
non-data randomness coupling unless the source explicitly declares a fresh-seed
distributional target.  Removing records while holding later stage indices
fixed and reindexing the retained sequence are different semantics and must not
be conflated.

A trace map is

`tau = Tau(z_{1:T}, w_{0:T}, F_{1:T}, xi_{1:T})`.

The unlearner receives `(w_T, S, z_S if allowed, F-description, tau)` and must
return the declared exact state or an explicitly metricized approximation.  It
does not receive `w_T^{(-S)}` or retained data not encoded in `tau`.

### Trace classes and operational information order

Named trace interfaces are:

- `T_final`: final state and declared update maps only;
- `T_agg`: final state plus specified sums/moments of updates;
- `T_ckpt(q)`: states at a fixed checkpoint schedule of spacing `q`;
- `T_grad`: per-step gradients evaluated on the realized trajectory;
- `T_sketch(r)`: declared rank-`r` Jacobian/Hessian sketches and their bases;
- `T_traj`: every realized state/update, but not necessarily the underlying data;
- `T_log`: full ordered data, update maps, randomness and replay information.

For a problem class `C`, deletion-query class `Q`, and deterministic traces,
`T_1 >=_{C,Q} T_0` means a universal decoder `g` satisfies
`Tau_0(h)=g(Tau_1(h))` for every history `h in C`.  It is strict,
`T_1 >_{C,Q} T_0`, only when all hold:

1. `T_1 >= T_0`;
2. no universal decoder maps `T_0` back to `T_1`;
3. two histories have the same `T_0` but different counterfactual answers for
   one common query in `Q`;
4. a universal decoder from `T_1` to the correct counterfactual answer exists,
   with storage and deletion time stated.

Thus extra bits or set inclusion alone do not make a deletion-relevant
hierarchy.  For randomized traces, the two decoder conditions are replaced by
simulation kernels and the correctness statement includes explicit failure or
distributional distance.

### Exact, certified, and approximate deletion

- **Exact:** output equals `w_T^{(-S)}` for every quantified history/query.
- **Certified:** a verifier using only declared information proves membership
  in an explicit set around the counterfactual target.
- **Approximate:** `d(U(tau,S),w_T^{(-S)}) <= epsilon` in a fixed state,
  prediction, or distribution metric and with stated probability.

These are different outputs.  Approximation cannot be inferred from a small
local Newton residual unless the metric and stability assumptions connect it
to the counterfactual.

### History, replay, and sufficient trace

**History** means the complete tuple appearing in `Tau`, not an informal
training narrative.  **Replay-equivalent** means the trace plus public update
description reconstructs every retained data/update/randomness item needed to
rerun the declared algorithm, regardless of compression or filename.

A trace is **sufficient** for `(C,Q)` only if a universal decoder returns the
counterfactual answer on every pair.  It is **minimal** only relative to a
declared preorder/cost model; a unique minimal bit string is not implied.

### Complete formulation fields

| Field | Frozen meaning |
|---|---|
| ML object | Finite declared update composition and deletion-query class |
| Observable input | Final state, deleted identifiers/data if allowed, update description and named trace |
| Intervention/counterfactual | Remove `S` and rerun under fixed order/randomness semantics |
| Target output | Exact/certified/metricized approximate `w_T^{(-S)}` |
| Allowed oracle | Only declared trace and update evaluation; retraining is evaluation, not input |
| Computation model | Exact rational/update-circuit model first; randomized/real arithmetic separately labeled |
| Finite decisive object | Collision histories plus a sufficient decoder for a named intermediate trace class |
| Asymptotic variables | `T`, dimension `d`, deletions `|S|`, storage bits/words, update time and error `epsilon` |
| Theorem quantifiers | For all histories in `C` and queries in `Q`; probability over declared randomness only |
| Success/failure | Strict intermediate class with necessity and sufficiency, versus noninjectivity, replay, or encoding-size triviality |
| Practice mapping | Memory/deletion-time/accuracy policy for multistage training; not merely “more history helps” |

## R2-G03 — scalar exposure versus noncommuting curvature

### Quadratic and affine update object

For component

`f_i(x)=1/2 x^T H_i x - b_i^T x + c_i`, with `H_i` symmetric PSD,

one gradient step is the affine map

`Phi_{i,eta}(x)=A_i(eta)x+c_i(eta)`,
`A_i(eta)=I-eta H_i`, `c_i(eta)=eta b_i`.

For schedule `s=((i_1,eta_1),...,(i_T,eta_T))`,

`x_T(s)=A_{i_T}(eta_T)...A_{i_1}(eta_1)x_0
          + sum_{t=1}^T A_{i_T}(eta_T)...A_{i_{t+1}}(eta_{t+1}) eta_t b_{i_t}`.

This full ordered product is exactly computable from the input but is not a
compressed characterization.

### Exposure, order, schedule, and quality

- **global scalar exposure:** `E_global(s)=sum_t eta_t`;
- **per-component exposure vector:** `E_i(s)=sum_{t:i_t=i} eta_t`;
- **quality-weighted exposure:** `E_q(s)=sum_t eta_t q_{i_t}` for quality labels
  `q_i` declared before observing the compared terminal outcomes.

Two schedules have **matched scalar exposure** only after naming which of these
equalities is required.  Per-component matching is stronger than matching only
the global sum or `E_q`.  Component/order is the word `(i_1,...,i_T)`;
learning-rate schedule is the time-indexed vector `(eta_1,...,eta_T)`.  Swapping
components while keeping step positions is not the same intervention as
swapping the learning rates with components.

An admissible **quality** label must be computable before the order comparison,
for example a supplied data-source rating or expected component loss/gradient
under a fixed reference distribution and reference point.  A label defined by
the observed benefit of placing the component early/late is circular.

### Terminal risk and commutation

**Terminal risk** is a predeclared functional such as
`R(x_T)=sum_i alpha_i f_i(x_T)` with fixed nonnegative `alpha_i`, or a supplied
evaluation quadratic.  Terminal parameter difference and terminal risk
difference are not interchangeable.

Matrix-curvature commutation is `[H_i,H_j]=H_iH_j-H_jH_i=0`.  Full affine-map
commutation is

`Phi_{j,beta} o Phi_{i,alpha} = Phi_{i,alpha} o Phi_{j,beta}`

as maps for the named step sizes.  Using homogeneous coordinates,

`G_i(eta)=[[I-eta H_i, eta b_i],[0,1]]`,

this is `[G_j(beta),G_i(alpha)]=0`.  Matrix commutation does not imply affine
commutation when the bias/centers differ.

The **pairwise commutator summary** must state whether it stores every matrix
commutator, every affine commutator, their norms, or only an aggregate sum.
These summaries have different information and cannot be silently exchanged.

### Exact, perturbative, and asymptotic claims

- **exact finite:** equality of the displayed finite polynomial/product;
- **perturbative:** equality up to a stated degree with a normed remainder and
  step-size domain;
- **asymptotic:** a limit/rate as epochs, sample count, or step sizes vary.

A BCH expansion without a controlled remainder is perturbative, not an exact
finite characterization.  Absence of a higher-degree term in two steps does
not establish its absence for longer words.

### Complete formulation fields

| Field | Frozen meaning |
|---|---|
| ML object | Explicit finite quadratic components, initialization, schedule and evaluation risk |
| Observable input | `H_i,b_i`, predeclared quality labels, order and learning rates |
| Intervention/counterfactual | Compare named permutations/LR assignments with a declared exposure invariant |
| Target output | Exact terminal parameter or predeclared terminal-risk difference |
| Allowed oracle | None beyond rational/symbolic linear algebra on supplied data |
| Computation model | Exact rational finite products; floating point only separately labeled |
| Finite decisive object | Two- and three-component PSD rational systems under matched exposure |
| Asymptotic variables | Step size, epochs, component count, condition number; only when explicitly invoked |
| Theorem quantifiers | All schedules/components in a stated class, or a stated existence counterexample; exact versus approximate explicit |
| Success/failure | Nonstandard compressed boundary with ML consequence, versus full-product tautology/standard order algebra |
| Practice mapping | Whether pretraining data quality and LR can be co-designed from observable quantities, not post hoc outcomes |
