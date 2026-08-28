# G07-I01 Proof-Route Feasibility Comparison

## 1. Audit Standard

Each route is pushed to its first implication that cannot be obtained by
notation, standard performance difference, or the reward-only identity.  No
route is credited merely for restating the candidate rectangle bound.  The
common test is whether the route controls transition-induced, model-dependent
occupancy terms using only own-model feature-mean coverage and low uniform IBE.

## 2. Route A — Bellman Telescoping / One-Sided Optimality

```text
Core identity:
For policies pi and mu, performance difference can be written either under
d_M^pi using A_M^mu, or the optimality gap can be written under d_M^mu using
the Q_M^* action gap. Applied to cross-model optima, one representation uses
the covered own optimum but requires evaluation of the cross policy; the other
uses optimal Q structure but integrates under an uncovered cross occupancy.

New lemma required:
A Cross-Model One-Sided Telescoping Lemma that bounds the sum of the two
model-specific transition mismatch/action-gap terms by
O(B d^(3/2) H(H+C) epsilon_BE), without evaluating arbitrary policies and
without cross-model coverage.

Observable inputs:
Only tuple rewards, sampled next states, known features, H,d,A, and declared
confidence/optimization tolerances. Optimal occupancies, cross occupancies,
model-specific Bellman maps, and Q* are not observable.

First unresolved implication:
Own-model coverage of m_{M,pi_M^*} and m_{M',pi_M'^*}, plus equality of the
observed tuple law, must control expectations of model-specific approximate
Bellman residuals along d_M^{pi_M'^*} and d_M'^{pi_M^*}. Neither cross
occupancy is covered, and the two approximate maps need not align.

Could that implication be false?:
Yes. The transition family T_gamma in the countermodel audit makes a cross
optimum enter a data-null feature direction even though both own optima are
covered. Its rectangle is only linear in IBE, so it does not refute the target,
but it disproves the intermediate claim that cross occupancy is automatically
covered or observable.

Known theorem that almost supplies it:
The anchor's Lemma B.1/B.4 manufactures approximate policy evaluation by
smoothing and pays epsilon_BE/sigma. Online low-IBE work can actively collect
the missing directions. Neither gives a one-sided cross-model telescope under
the frozen tuple information.

Would success still preserve exact baseline?:
Yes, if the new lemma uses only uniform IBE and own optimal feature means.
Adding policy completeness or cross-policy coverage would fail identity.

Computational status:
Unresolved. Even a population telescope would not specify how to identify its
two model-specific optimal policies from tuples.

ICLR-level structural message:
Global optimality cancels the first-order component of transition ambiguity
when the two one-sided inequalities are added, avoiding arbitrary-policy
evaluation and smoothing.

Disposition:
BLOCKED / DOES NOT CROSS THE TRANSITION STEP. The exact place that would replace
epsilon_BE/sigma is identified, but no valid inequality controls it.
```

### Route-A algebraic diagnosis

The optimal-Q representation gives

`V_M^*-V_M^{pi'}
 = sum_h E_{d_{M,h}^{pi'}}[V_{M,h}^*(x)-Q_{M,h}^*(x,pi'_h(x))]`.

Low IBE allows backward construction of approximately linear greedy backups,
but the expectation is under `d_M^{pi'}`.  For `pi'=pi_M'^*`, this is precisely
the cross occupancy excluded from the coverage promise.

The alternative performance-difference representation uses the covered
`d_M^{pi_M^*}` but requires `Q_M^{pi_M'^*}`, an arbitrary-policy evaluation
object.  Under low IBE alone this returns to the policy-completeness/smoothing
step that causes the anchor's `epsilon_BE/sigma` loss.  Adding the two model
inequalities does not make either occupancy or either evaluation function
common.

## 3. Route B — Occupancy LP / Primal--Dual Certificate

```text
Core identity:
For a fully known finite MDP, the occupancy LP maximizes <mu,r> subject to flow
constraints; its Bellman dual enforces V_h >= r_h + P_h V_{h+1}. Optimality is
zero primal--dual gap and complementary slackness.

New lemma required:
A Feature-Projected Robust Strong-Duality Lemma showing that low IBE plus
coverage of the optimal feature mean turns every model-dependent flow mismatch
in the cross primal--dual gap into O(H(H+C) epsilon_BE), while requiring no
transition-model or occupancy realizability.

Observable inputs:
Tuple feature covariances and sampled Bellman targets. Full state occupancies,
flow matrices, off-support kernels, the occupancy polytope, and its optimization
oracle are not observable.

First unresolved implication:
Value-side approximate greedy-backup closure must imply a finite-dimensional,
data-defined approximation of each compatible model's feasible occupancy-flow
set with a uniformly small duality-gap distortion.

Could that implication be false?:
Yes. Low IBE constrains a class of value backups; it does not realize transition
kernels or characterize the image of all occupancy flows. Models can share all
tuple moments yet have different off-support feasible occupancy bodies.

Known theorem that almost supplies it:
Feature-occupancy gradient methods obtain primal--dual algorithms when reward
and transitions are linearly realizable and a covariance direction is covered.
Robust-MDP LP/dynamic-programming results assume an explicitly represented
uncertainty set and state model. Both add objects forbidden here.

Would success still preserve exact baseline?:
Only if the projected-flow lemma follows from IBE itself. Assuming a linear MDP,
known occupancy body, or planning oracle would not preserve the baseline.

Computational status:
Negative for the present skeleton. Its variables and flow constraints cannot be
formed from tuples/features without state/model access.

ICLR-level structural message:
Optimal feature-mean coverage is exactly the primal direction needed to control
the dual perturbation, even though the full occupancy is unidentified.

Disposition:
BLOCKED AT AN UNJUSTIFIED VALUE-TO-FLOW IMPLICATION. The currently available LP
route silently imports model realizability or an occupancy oracle.
```

### Route-B exact cross-gap decomposition

With known finite models, evaluating a dual value `V` under the other model
creates terms of the form

`<mu_M^*, (P_M-P_M')V>`

plus infeasibility because `mu_M^*` does not satisfy `M'`'s flow constraints.
Feature-mean coverage can control `<m_M^*,w>` only after `(P_M-P_M')V` is
represented by a data-identified linear coefficient.  Uniform IBE provides
separate approximate coefficients for each model and every greedy linear
continuation, not equality of those coefficients or projected flow feasibility.

## 4. Route C — Robust Decision / Minimax Model Selection

```text
Core identity:
If one coherent selection s of covered optima satisfies
sup_{M,M'} R_x(M,M';s(M),s(M')) <= delta, then choosing s(M_0) for any
reference M_0 gives sup_M[V_M^*-V_M^{s(M_0)}] <= delta.

New lemma required:
The Coherent Optimality-Rectangle Lemma bounding rho_x by
O(B d^(3/2) H(H+C) epsilon_BE), plus a tuple-implementable separation oracle for
the promised compatible class and coherent selection.

Observable inputs:
The outer empirical tuple constraints and features. The promised class K_C,
its model values, covered-optimum sets, and rho_x are not observable.

First unresolved implication:
Uniform IBE and own-model mean coverage must bound the robust optimal-decision
diameter of K_C; then membership and optimization over K_C must admit a finite
polynomial representation.

Could that implication be false?:
Yes. The first part is exactly the unproved scientific claim, while the second
can fail because K_C membership contains planning and model-relative occupancy
coverage over unknown transitions.

Known theorem that almost supplies it:
Decision-estimation coefficients and the 2026 offline Ordec framework formalize
the model-versus-policy robust decision game. Minimax-regret robust-MDP work
optimizes over explicitly supplied finite uncertainty sets. They do not prove
that low IBE and anchor mean coverage make this diameter linear or the class
tuple-tractable.

Would success still preserve exact baseline?:
The diameter inequality could. Supplying an explicit compatible-model list,
model simulator, planning oracle, or Q*/density-ratio realizability would not.

Computational status:
Information-theoretic only. No data-defined polynomial membership/separation
oracle is available.

ICLR-level structural message:
Optimality converts estimation ambiguity into a small robust decision diameter,
separating what must be estimated from what must merely be decided.

Disposition:
LOGICALLY CLEAN SELECTOR CONVERSION, BUT THE ROUTE PACKAGES RATHER THAN SOLVES
THE TRANSITION OBSTRUCTION AND COLLIDES conceptually with robust decision
coefficients.
```

## 5. Cross-Route Comparison

| Route | Passes reward-only base case? | First transition-side obligation | Requires hidden object now? | Route status |
|---|---:|---|---|---|
| A Bellman telescope | Yes | control cross-occupancy/action-gap terms without arbitrary-policy evaluation | cross occupancy or cross policy value | blocked |
| B occupancy LP | Yes | derive observable feature-flow constraints from value-side IBE | occupancy polytope/transition flow | blocked |
| C robust decision | Yes formally | prove robust diameter bound rather than define it | promised model class and coherent selector | information-theoretic only |

All three stop at the same root issue viewed from different dual sides:

> **Own-model feature-mean coverage does not provide an observable bridge from
> model-specific low-IBE Bellman maps to cross-model, policy-dependent
> transition occupancies.**

Route A exposes the missing expectation inequality, Route B exposes the missing
flow representation, and Route C names the resulting robust decision diameter.
None crosses this implication.  This is preregistered strong evidence for
parking unless the algorithm or countermodel audit supplies a new bridge.

## 6. Reviewer-2 Audit

The strongest attack survives:

> “The rectangle is a reward-only identity. For transitions, either you evaluate
> an uncovered cross policy, assume a model/occupancy oracle, or rename the
> desired robust regret as a diameter.”

A credible answer would need a new one-sided transition lemma whose left side
is expressible through observed tuple Bellman moments and whose right side uses
only own optimal feature means. No route currently produces such a lemma.
