# G07-I01 Algorithmic and Complexity Audit

## 1. Verdict

No genuine polynomial-time, tuple-only algorithm skeleton was obtained.

The coherent rectangle lemma would imply existence of a robust policy, but its
natural algorithm optimizes over a promised compatible-model class whose
members, Bellman maps, optimal policies, occupancies, and coverage are not
represented in the learner input.  Replacing those objects by an explicit
finite model list, known transition kernels, or planning/occupancy oracles would
violate the frozen baseline.

This is a `PARK`-level failure, not an impossibility theorem: the audit does not
prove that no different polynomial algorithm can exist.

## 2. Learner Input and Finite Encoding

The frozen learner receives

`(H,d,A,phi,D,epsilon_BE,delta,tau)`

and feature-evaluation access with finite cost.  It does not receive:

- a finite list or parametric representation of candidate MDPs;
- an enumeration of all states or policies;
- off-support rewards/transitions;
- the true or candidate Bellman maps;
- optimal values/actions/occupancies;
- a simulator, planning oracle, occupancy oracle, or membership oracle.

Any polynomial-time statement must therefore charge only
`poly(n,d,H,|A|,log(1/delta),log(1/tau))` plus feature-evaluation and ordinary
finite-arithmetic costs.  A runtime polynomial in an unprovided state/model
description is not the frozen claim.

## 3. Candidate Skeleton A — Explicit Compatible-Model Minimax

Proposed optimization:

`min_pi sup_{M in K_C(D,epsilon_BE)} [V_M^*-V_M^pi]`.

### Variables and constraints

With a fully enumerated finite state space, variables would include every
reward parameter, every transition row, each model's value/occupancy variables,
and a policy.  Constraints would enforce observed transition likelihoods,
valid kernels, exact linear rewards, uniform IBE, global optimality, and
model-relative coverage.

### Audit

- **Convexity:** not established. `K_C` includes an existential globally
  optimal covered policy, Bellman maxima, model-dependent occupancies, and a
  minimax-regret objective. Even an explicit finite formulation is a coupled
  robust control problem, not the claimed saddle point by inspection.
- **Separation:** checking a proposed model requires all off-support
  state-actions and the full continuation-parameter box; checking `K_C`
  additionally requires planning and occupancy evaluation.
- **Input mismatch:** transition rows and state enumeration are not provided.
- **Runtime:** undefined in the allowed input size.

**Disposition:** invalid under the frozen information model.

## 4. Candidate Skeleton B — Bellman-Map Robust Program

The tuples can define empirical functions at sampled pairs,

`g_{h,i}(theta)=r_i+E[max_a <phi_{h+1}(x',a),theta> | x_i,a_i]`,

or finite-sample estimates of them. One might optimize over coefficients
`w_h(theta)` whose predictions match these functions on observed features.

### Audit

1. The anchor IBE map is an arbitrary map from a continuum `B_{h+1}` to
   `B_h`; no finite parameterization is promised.
2. Observed constraints do not verify uniform approximation on unobserved
   state-actions, which is part of compatibility.
3. A finite theta-net is exponential in dimension at the needed resolution and
   still does not reveal off-support transitions; no piecewise-linear cell
   reduction has been proved.
4. Feasibility on observed tuples is therefore not membership in the compatible
   model class.
5. Even if a map were found, no observable constraint says that a policy is the
   globally coherent optimum selected in the rectangle lemma.

**Disposition:** finite observed moment fitting is implementable, but it does
not implement the population selector or certify the theorem premise.

## 5. Candidate Skeleton C — Occupancy/Variational-Inequality Saddle Point

One could formally write

`find (mu,q) such that robust Bellman inequalities hold and
 <mu, Bellman_slack(q)> <= eta`

over all compatible dynamics.

### Audit

- `mu` ranges over an unknown model-dependent occupancy body.
- flow feasibility contains unknown transition kernels;
- a linear optimization oracle over occupancies is a planning oracle;
- feature means alone do not characterize conditional flows;
- low IBE is a value-backup property, not a linear-MDP feature-flow model;
- “solve the saddle point” therefore hides both the feasible set and its
  separation oracle.

**Disposition:** invalid unless a new value-to-flow representation lemma is
proved. Assuming the occupancy polytope changes the exact setting.

## 6. Candidate Skeleton D — Anchor Tuple Algorithm plus One-Sided Filter

The only fully specified tuple-only polynomial procedure in the exact baseline
is the anchor-style actor/critic route.  A proposed optimality filter would need
to discard policies or critics that violate a one-sided certificate.

The data do not reveal which compatible model is true, which optimum is the
covered one, or the advantage of an off-support deviation.  An empirical
one-sided Bellman residual on sampled features cannot certify global optimality
or cross-model coherence.  Without the missing transition lemma, the filter
either keeps the anchor smoothing step and its square-root term or assumes
unobserved information.

**Disposition:** implementable only at the known square-root rate; no linear
algorithm skeleton results.

## 7. Answers to the Twelve Required Questions

| Question | Audit answer |
|---|---|
| 1. Actual learner input | `H,d,A,phi,D,epsilon_BE,delta,tau`; no model/state list or oracle. |
| 2. Optimization variables | Natural robust formulations need a policy plus candidate transitions, values, Bellman maps or occupancies; these are not finitely represented. |
| 3. Convexity | No valid tuple-level convex formulation established. Explicit robust regret with promised-model membership is coupled/nonconvex in the natural variables. |
| 4. Tuple-only separation oracle | None. Observed Bellman moments cannot test off-support uniform IBE, promised-model membership, or global coherent selection. |
| 5. State/policy enumeration | Every explicit-model skeleton requires it; the frozen learner cannot charge runtime to an unprovided enumeration. |
| 6. Unknown rewards/transitions | Robust formulations optimize over them and therefore require a representation not contained in tuples. |
| 7. Planning/occupancy/Bellman oracle | All three natural skeletons hide at least one; no such oracle is allowed. |
| 8. Runtime dependence | No valid `poly(n,d,H,|A|,log(1/tau))` bound can be stated for the proposed robust programs. |
| 9. Confidence membership | Not decidable from the supplied finite representation as currently defined. |
| 10. Nonunique optimum | Population coherent selection handles it existentially; computing that selection is unresolved. |
| 11. Information-theoretic selector | Exists conditionally on the candidate lemma, but is below the frozen ICLR bar without a same-model complexity separation. |
| 12. Hidden statistical--computational separation | Possible in principle, but no reduction or oracle barrier is available; it cannot be asserted as an explanation. |

## 8. Complexity Integrity Result

The polynomial-time part of the I01 card is not supported by a concrete
optimization object and implementable oracle.  The failure is upstream of
finite-sample concentration: even in the population setting, the learner cannot
construct or test the promised compatibility class or its coherent selector
from tuples/features.

The card is not formally killed because this audit establishes absence of a
current route, not necessity of a forbidden oracle for every possible
algorithm.  It does, however, fail the frozen `SELECT` conjunction and places
the best presently credible result—an information-theoretic conditional
diameter statement—below the ICLR minimum bar for I01.
