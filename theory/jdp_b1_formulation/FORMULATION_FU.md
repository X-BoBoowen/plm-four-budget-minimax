# JDP-B1-FU — Conditional T-Independent Upper Formulation

Label: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`  
Admission: `NOT SOURCE-ADMITTED — FATAL GATE 1 FAIL`  
Purpose: diagnostic card only; it is not an Idea or candidate theorem.

The card below uses an explicitly marked normalized completion `C_norm` only
to expose the proof obligations. `C_norm` is not claimed to be the missing
official source specification.

## 1. Exact theorem statement

**Conditional target FU (`C_norm`; unproved).** There exist universal constants
`C,c>0` and a horizon-aware randomized algorithm `Alg_U` such that for every
`T>=2`, `d>=1`, `K>=2`, `epsilon in (0,1]`, `delta in [0,1/4]`, failure
probability `tau in (0,1/4)`, every parameter `theta*` with `||theta*||_2<=1`,
every exogenous sequence of finite decision sets
`A_t subset B_2^d(1)` with `|A_t|<=K`, and every conditionally
1-sub-Gaussian reward-noise process, `Alg_U` is future-only
`(epsilon,delta)`-JDP and, with probability at least `1-tau`,

`R_T <= C sqrt(d T log(2KT/tau)) log(2T)`

`      + (C d/epsilon) log^2(2dKT/tau) q_delta`,

where `q_delta=1` for `delta=0` and
`q_delta=sqrt(log(2/delta))` for `delta>0`.

The algorithm is required to run in time
`poly(T,d,K,log(1/tau),log(1/max{delta,2^{-T}}),1/epsilon)` and space
`poly(d,log T)`. The additive privacy term contains no `T^alpha` for any
`alpha>0`; only displayed logarithms may involve `T`.

## 2. All quantifiers

The order is

`exists Alg_U, C -> for all parameters -> for all exogenous A_{1:T}`

`-> for all legal martingale-noise kernels -> probability over Alg_U and noise`.

The privacy inequality is for every round, every pair of fixed neighboring
record sequences and every measurable future-action event. No context law,
covariance, margin, diversity, gap, anti-concentration, or future context is
available.

## 3. Parameter regime

The target is nonvacuous when the right-hand side is `o(T)`, e.g. for fixed
privacy and `d polylog(dKT)=o(sqrt(T))`. It includes pure DP as a separate
branch and permits `d>T` only when the displayed bound is interpreted with
the trivial cap `2T`; this cap is elementary but omitted from the main display.

## 4. Source-interface match

It matches the official future-only output, bandit feedback, finite `K`, and
exogenous arbitrary decision-set sequence. It does **not** match the source on
scale because `C_norm` inserts `||theta*||<=1` and `A_t subset B_2^d(1)`. It
also fails to specify how an unbounded sub-Gaussian realized reward is made a
finite-sensitivity private record. Therefore the match fails at fatal Gate 1.

## 5. Known theorem endpoints

- Azize--Basu p. 4 reports the Shariff--Sheffet adversarial-context upper with
  privacy correction `d^(3/4)sqrt(T log(1/delta))/sqrt(epsilon)`.
- Shariff--Sheffet Claim 7 plus Thms. 5 and 8/Cor. 10 or Prop. 11/Cor. 12 give
  a future-only JDP tree mechanism and a changing-regularizer UCB analysis,
  but under bounded record sensitivity and with a `T`-growing correction.
- Chen Thm. 5.3 plus Thm. 6.2 gives information-weighted private regression
  and a `T`-independent price under i.i.d. contexts and `a_{-t}` JDP.
- Sarmasarkar Thms. J.4--J.8 provide private releases, switching privacy and
  regret under adversarial contexts, but under bounded GLM records and with a
  `T`-growing correction.
- He Prop. 4.3 gives the additive lower endpoint `d/(epsilon+delta)` under
  stochastic contexts; FU's `d/epsilon` scale is not below it in the usual
  small-privacy regime.

## 6. Proposed controlling quantity

The proposed quantity is the cumulative private confidence width

`W_T=sum_t w_t(a_t)`,

where each `w_t(a)` is measurable from the current raw set and a private
past-data transcript. Unlike a determinant or condition number, the theorem
would require a uniform deterministic bound on `W_T` in terms of only
`d,K,T,epsilon,delta,tau`; it cannot hide a positive power of `T` in an
unbounded data-dependent term.

## 7. ML consequence

Under the completed model, privacy of both contexts and rewards would be
asymptotically lower order even for worst-case exogenous user/context arrival.
This would separate the cost of private sequential sufficient statistics from
the `sqrt(T)` cost of exploration.

## 8. Surprise

Every source-compatible adversarial-context private algorithm presently
audited pays a `T`-growing correction, while the known near-free construction
uses i.i.d. context sampling. FU would show that the distributional averaging
is unnecessary.

## 9. Tightness target

The target privacy scale is `d/epsilon` up to logarithms, matching the small-
`delta` order of He Prop. 4.3. The nonprivate term targets the finite-action
contextual-bandit order up to logarithms. No exact matching statement is
claimed because the official note does not freeze the normalization.

## 10. Required assumptions

Only the five `C_norm` completions are used: unit action norm, unit parameter
norm, conditionally 1-sub-Gaussian noise, exogenous decision sets, and the
official future-only JDP output. No stochastic context law or structural
condition is allowed. The first two assumptions are nevertheless additions to
the controlling source and are fatal for this phase.

## 11. Observability

At time `t`, the learner observes `A_t`, its past selected actions and rewards,
and its internal private transcript. It does not observe `theta*`, future sets,
a context distribution, covariance, an optimal policy, or counterfactual
rewards. `w_t(a)` must be computable for each of at most `K` current actions.

## 12. Computational claim

The target is polynomial time in the displayed parameters and cannot call a
planning, covariance, distribution, or offline-regression oracle. The finite
action maximization itself costs `O(Kd)` once estimates and widths exist. No
anytime claim is made: naive doubling can spend privacy repeatedly, and no
published source-exact theorem preserves both JDP and the stated additive term.

## 13. Finite mathematical object

For a fixed horizon, the candidate object is a causal transcript
`Z_1,...,Z_T`, estimates `hat theta_t`, and width tables
`{w_t(a):a in A_t}`. A falsifier consists of a finite neighboring pair of
record sequences plus one width/confidence or privacy violation.

## 14. Proposed central lemma

**`L_U` (unproved private-width lemma).** Under `C_norm`, a polynomial-time
causal mechanism produces a transcript and pairs `(hat theta_t,w_t)` such
that simultaneously:

1. the past-data transcript used after each round is `(epsilon,delta)`-DP
   under one-round record replacement;
2. with probability `1-tau`, for every `t` and `a in A_t`,
   `|<a,hat theta_t-theta*>|<=w_t(a)`;
3. for the optimistic action selected from these objects,
   `sum_t w_t(a_t)` is at most the right-hand side in Field 1 divided by two;
4. all outputs are computable in the complexity claimed in Field 12.

The negation is finite at fixed `T`: every candidate mechanism has either a
neighboring-transcript privacy violation, a legal finite instance with a
confidence failure above `tau`, a width-sum violation, or a runtime violation.

## 15. Published upstream lemmas

- Shariff--Sheffet Claim 7: a DP sequence of sufficient statistics implies
  future-only JDP by post-processing.
- Shariff--Sheffet Prop. 4 and Thm. 5: confidence and regret with changing
  regularizers, but their perturbation parameters yield the old rate.
- Chen Thm. 5.3: private information-weighted regression, but for i.i.d.
  samples from one covariate distribution.
- Sarmasarkar Thms. J.4--J.7: continual private releases and switching
  privacy, but for a bounded GLM record and a different rate.

None is an exact upstream theorem for `L_U`.

## 16. Published downstream reductions

Conditional on the confidence event, optimistic selection gives
`instantaneous regret <=2w_t(a_t)` by two applications of the confidence
inequality and the maximizing property. Summing is complete algebra. If the
entire past-data transcript is DP, Shariff--Sheffet Claim 7 supplies the
future-only JDP conversion. These two edges do not supply `L_U` itself.

## 17. Every unproved logical edge

1. finite-sensitivity handling for an unbounded sub-Gaussian reward;
2. a JDP mechanism whose sequential utility has an additive, not
   `sqrt(T)`, privacy contribution;
3. simultaneous confidence under adaptively selected actions and arbitrary
   exogenous decision sets;
4. a cumulative-width theorem with the stated dimension/privacy dependence;
5. the pure-DP branch;
6. the claimed polynomial implementation of the new mechanism.

## 18. Proof-obligation DAG

`source completion -> private transcript -> adaptive confidence -> width sum`

`-> optimistic algebra -> regret`, with a parallel
`private transcript -> Claim 7 -> future-only JDP` branch. Exact edge labels
and bridge counts are in `BRIDGE_DAG_AUDIT.md`.

## 19. Number of independent new bridges

At least **three** after the model completion: (i) unbounded-record private
mechanism/utility, (ii) adversarial adaptive-design confidence plus width
control, and (iii) the pure-DP version. Even restricting to `delta>0` and
bounded rewards leaves both (i) and (ii). Naming their conjunction `L_U` does
not make FU single-bridge.

## 20. Easiest falsifier

Give a finite sequence of nearly collinear and then orthogonal decision sets
for which any DP transcript either accumulates continual-release noise in the
new directions or violates the claimed width sum. A second immediate
falsifier is a pair of unbounded reward records: without a declared clipping
map, finite Gaussian sensitivity is undefined.

## 21. Boundary cases

`K=1` gives zero regret; `T=1` makes future-only privacy vacuous; `d=1` reduces
to a scalar sequential problem; `epsilon->infinity` removes the privacy term;
`epsilon->0` makes the display vacuous unless capped by `2T`; `delta=0`
requires a separate pure mechanism. Constant/repeated sets recover fixed
linear-bandit behavior. Orthogonal sets maximize design turnover. Adaptive
contexts are outside the official fixed-sequence definition. Zero noise is
legal; noise above the 1-sub-Gaussian proxy is not. The i.i.d. subclass is
covered by Chen only under its different output/model conventions.

## 22. Direct-collision risk

Chen Thm. 6.2 is the closest theorem and has the desired `T` exponent, but its
context quantifier is i.i.d. Sarmasarkar Thm. J.8 matches adversarial contexts
but not the target privacy exponent. No direct same-interface collision was
identified in the mandatory full texts; this non-collision earns no novelty
credit and is not reached as a fatal-gate decision after Gate 1 fails.

## 23. Theorem-drift risk

The most likely drift is to insert a known context distribution, a covariance
floor, a gap, public contexts, bounded rewards without declaring the change,
or `a_{-t}` JDP because a modern theorem uses it. Any such move changes the
authorized source model.

## 24. ICLR paper story

If a correctly typed single lemma existed, the story would be: near-free joint
privacy is not a stochastic-context artifact; a new private confidence-width
principle controls arbitrary user arrival and matches the information lower
scale. The present card does not supply that lemma and therefore does not meet
the paper floor.

## 25. Strongest Reviewer-2 rejection

“The theorem is not source-exact, and the central lemma merely bundles a new
continual private mechanism with a new adversarial adaptive-design confidence
theorem. Chen's stochastic estimator and Sarmasarkar's adversarial bandit
analysis do not compose into the claimed result.”

## Disposition

`KILL JDP-B1-FU AT FATAL GATE 1 — SOURCE MODEL CANNOT TYPE THE TARGET`.

The off-gate dependency audit independently finds multiple new bridges; it is
diagnostic only because sequential gates stop at the first failure.
