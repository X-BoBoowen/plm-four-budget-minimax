# G07-I06 Interpolation Audit

## Verdict

**Terminal status: `KILL`.**

The frozen theorem is the specific geometric-mean law

\[
  \sqrt{\varepsilon_{BE}(\varepsilon_{BE}+\Delta)}.
\]

It fails the preregistered structural and lower-bound gates.  Global
`Delta`-optimality does not control the local advantage ambiguity on which a
slack-sensitive Bellman product inequality would have to act.  The three
natural ways of tuning comparator slack—reward scaling, a rare branch, and an
initial mixture—do not produce the claimed product law while preserving the
frozen IBE definition.  No matching lower mechanism remains after the exact
fork audit.  This is a death of **G07-I06 under its original ID**; it is not a
proof that every possible interpolation theorem is false.

## 1. Frozen Claim and Required Structural Inequality

The card requires, uniformly over every covered comparator with
`V* - V^{pi_Delta} <= Delta`, an upper and a matching lower of order

\[
  g(\varepsilon,\Delta)
  = \sqrt{\varepsilon(\varepsilon+\Delta)}.
\]

Its intended nonadditive step is a slack-sensitive ambiguity inequality of the
schematic form

\[
  \text{harmful Bellman ambiguity}
  \lesssim \sqrt{\varepsilon\,(\varepsilon+\Delta)}.
\]

Endpoint compatibility is not a derivation: infinitely many functions equal
`Theta(epsilon)` at `Delta=0` and `Theta(sqrt(epsilon))` at constant `Delta`.
A proof needs a local quantity controlled jointly by the uniform IBE budget and
comparator slack.  The audit below shows that the scalar slack does not provide
that local control.

## 2. Global Slack Does Not Imply Local Stationarity

### Exact one-dimensional witness

Consider linear maximization of `f(x)=x` over `[0,1]`.  The comparator
`x_Delta=1-Delta` is exactly `Delta`-optimal, but the feasible directional
derivative toward the optimum is

\[
  f'(x_\Delta;1-x_\Delta)=1,
\]

independent of `Delta`.  Exact optimality gives the variational inequality that
all feasible first-order improvement directions are nonpositive; global
`Delta`-optimality gives only an integrated objective deficit.  It does not
give an `O(Delta)` local advantage bound.

**Evidence label:** `EXACT SYMBOLIC RESULT`.

### Sequential rare-state witness

At an `H=2` root, let a state `z` be reached with probability `p`.  At `z`, the
comparator chooses an action with reward zero while another action has reward
one.  Elsewhere it is optimal.  Then

\[
  V^*-V^{\pi_\Delta}=p=\Delta,
  \qquad
  \max_a Q^*(z,a)-Q^*(z,\pi_\Delta(z))=1.
\]

Thus `Delta -> 0` can reflect *where* a unit local mistake occurs rather than a
shrinking local advantage.  A global scalar cannot distinguish this from small
advantages spread over common states.  Since the I06 theorem quantifies over
every comparator with the same `(Delta,C)`, its proposed local product control
cannot follow from comparator slack alone.

**Evidence label:** `EXACT SYMBOLIC RESULT` about slack versus local advantage.
This is **not** an IBE lower-bound construction and is not labelled a
counterexample to the complete theorem.

## 3. Three Hardness-Preservation Attempts

### 3.1 Reward scaling

Suppose a hard instance's rewards are multiplied by `lambda`.  In the anchor
definition, uniform IBE is a supremum over the full declared backup-parameter
box.  Scaling rewards alone need not scale the transition-generated Bellman
approximation defect, because the supremum still contains the same unscaled
continuation-value parameters.  Scaling the feature/value parameter box as
well would alter the frozen model constants rather than instantiate the same
theorem.

Even in a homogeneous subfamily where every relevant quantity does scale,
`Delta` and comparator regret both scale linearly with `lambda`; this produces
no square-root product.  Therefore reward scaling is not a valid matching-lower
mechanism for the claimed rate.

**Evidence label:** `EXACT SYMBOLIC RESULT` about homogeneity and the uniform
IBE quantifier; no global impossibility claim.

### 3.2 Rare branch

Place an arbitrary-comparator hard component behind a branch of probability
`p`.  If its original comparator slack and regret are `(Delta_0,G_0)`, the
root-level quantities become

\[
  \Delta'=p\Delta_0,\qquad G'=pG_0.
\]

Uniform IBE is a supremum over state-action backups, so it does not acquire the
same factor `p`; it remains governed by the hard branch's local defect.  Sending
`p` to zero therefore makes the hard regret vanish linearly with `Delta'`.  It
does not preserve `Omega(sqrt(epsilon_BE))` regret at arbitrarily small positive
slack and does not yield `sqrt(epsilon_BE Delta')`.

**Evidence label:** `EXACT SYMBOLIC RESULT` for this construction template.

### 3.3 Initial-context mixture

Mix a hard context and an easy context at the initial distribution with weight
`p`.  Values, comparator slack, and regret are affine in `p`, while the anchor's
uniform IBE is the maximum local approximation defect across the contexts.  The
same mismatch as in the rare-branch construction remains.  Mixture tuning
therefore provides a linear tradeoff, not a geometric mean.

**Evidence label:** `EXACT SYMBOLIC RESULT` for this construction template.

## 4. Relation to the Exact-Fork Audit

The shared exact-fork probe tested three distinct cancellation mechanisms.  It
found no family simultaneously providing a covered globally optimal comparator,
low uniform IBE, observational equivalence, and square-root separation.  In
particular:

- paired latent-state cancellation loses feature-mean coverage;
- initial-branch cancellation pays IBE at the same scale as the value gap;
- stagewise cancellation violates the stagewise coverage requirement.

Consequently, I06 has neither its required linear `Delta=0` theorem (which is
still only the I01 program) nor a surviving exact/near-exact hard family from
which to calibrate a two-parameter matching lower.  The I06 card cannot treat
the two desired endpoints as established ingredients.

## 5. Continuous, Threshold, and Discontinuous Structures

| Structure | Evidence after audit | Status under I06 identity |
|---|---|---|
| Continuous geometric mean | Endpoint interpolation only; no local product inequality; no matching lower mechanism | Refuted as a supported research program; frozen fatal gates fire |
| Threshold transition | Logically possible, but no threshold parameter or preserving family was derived | Not G07-I06 and not generated |
| Discontinuity at `Delta=0` | The global/local witness makes it conceptually plausible, but no arbitrarily-small-positive-`Delta` square-root hard family satisfying all frozen constraints was obtained | Not a theorem; would require a new ID and fresh generation gates |

No search failure above is converted into a positive theorem.  In particular,
the audit does **not** assert continuity, a threshold, or discontinuity.

## 6. Learner Knowledge of Delta

The card says the learner should not need the comparator or its exact slack.
Adaptation to an unknown upper bound `Delta` could in principle be handled by a
model-selection wrapper if a valid nested family of certificates existed.
That is not the fatal issue here.  The fatal issue precedes adaptation: the
assumption `V*-V^{pi_Delta}<=Delta` supplies no local certificate for any member
of such a family.

## 7. Targeted Collision and Reviewer Audit

- **Closest theorem:** the anchor gives a square-root IBE guarantee against an
  arbitrary covered comparator.  Gap-dependent and fast-rate offline-RL work
  controls different local gap, pointwise-error, density-ratio, or realizability
  structures; it does not derive the I06 product from a global comparator
  deficit.
- **Exact difference:** I06 asks for a two-parameter minimax law under only
  feature-mean comparator coverage and global `Delta`-optimality.
- **Materiality if true:** high, because a matching law would change the IBE
  exponent with demonstration quality.
- **Collision finding:** no direct theorem was identified in the targeted
  formulation search.  This is a qualified search non-result, not novelty
  evidence.
- **Strongest Reviewer 2 objection:** the square-root product is chosen to join
  endpoints, whereas `Delta` does not control the location or magnitude of
  local advantages.
- **Distance to ICLR bar:** fatal rather than incremental.  Both the new
  structural inequality and a matching two-scale hard family are missing.

## 8. Gate Accounting

The following frozen fatal gates fire:

1. **Geometric mean is endpoint/dimensional interpolation without a structural
   inequality.**
2. **No credible matching lower remains** after reward-scaling, rare-branch,
   mixture, and exact-fork checks.
3. **Global `Delta` does not control local advantage ambiguity.**

The audit did **not** establish the stronger gate that every arbitrarily small
positive `Delta` admits an exact-baseline square-root hard family.  That
unproved statement is not needed for the present `KILL` decision.

## 9. Identity-Preserving Death Record

`G07-I06 — Approximate-Optimality Exponent Interpolation` is killed under its
original ID.  It is not repaired into `anchor bound + Delta`, a threshold law,
or a discontinuity conjecture.  A future discontinuity program would require a
new ID and fresh generation, consistency, collision, distinctness, and ICLR-bar
audits; no such replacement is created in Phase 3A.
