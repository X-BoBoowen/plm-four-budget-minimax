# G07-I03 Margin-Exponent Audit

## 1. Terminal Verdict

**Status: `KILL`.**

The first fatal gate is the frozen protocol's localization gate: feature-mean
coverage is insufficient to turn the proposed optimal-occupancy margin condition
into the local pointwise/actionwise error control required by the candidate
tradeoff. The displayed exponent is an exact one-dimensional optimization once
that unavailable tradeoff is assumed. Existing primary results establish margin
fast rates only after supplying the missing pointwise/Lp estimation and
state-action or density-ratio coverage structure.

This is not a claim that no future margin theorem can ever be proved. It is a
decision that G07-I03's frozen candidate — an IBE-specific, mean-coverage,
matching exponent curve — has no valid mechanism under its stated assumptions.

## 2. Exact Calculus Audit

The proposed rate starts from

`F(sigma)=A epsilon_BE/sigma + B K sigma^(alpha+1)`,

where `A,B>0`. For `alpha>=0`, the stationary point satisfies

`sigma_*^(alpha+2)=A epsilon_BE/[B K (alpha+1)]`,

so

`sigma_*=[A epsilon_BE/(B K (alpha+1))]^(1/(alpha+2))`.

Substitution gives

`inf_sigma F(sigma)
 = c_alpha A^((alpha+1)/(alpha+2))
   (B K)^(1/(alpha+2))
   epsilon_BE^((alpha+1)/(alpha+2))`,

for an explicit positive constant `c_alpha`. Thus the exponent
`(alpha+1)/(alpha+2)` is an **EXACT SYMBOLIC RESULT** of balancing the two
postulated terms. The exponent itself is not a new theorem or structural
insight. Novelty would have to reside in proving both terms simultaneously under
the anchor tuple model and mean coverage.

## 3. Theorem-Level Neighbor Comparison

| Source | Operative margin/gap result | Extra structure relative to I03 | Collision finding |
|---|---|---|---|
| Hu–Kallus–Uehara (COLT 2021; full arXiv version) | Their margin Condition 1 controls small optimal-action gaps under occupancies of a policy class. Pointwise `Q*` error `a_n` yields regret of order `a_n^(alpha+1)`. Their linear-FQI example assumes Bellman completeness and full feature covariance. The later single-policy theorem converts an `L_p` `Q*` error using a margin under `d^{pi*}`, but requires coverage of `d^{pi*}` paired with uniform actions. | Pointwise/Lp `Q*` estimation plus completeness/full feature coverage or optimal-state all-action concentrability. | Not theorem-equivalent, but it already contains the generic sequential margin-to-regret mechanism. I03 must contribute the missing IBE/mean-coverage localization, not the exponent idea. |
| Chen–Jiang (UAI 2022) | A hard value gap makes version-space/MIS pessimism learnable under optimal-policy coverage. | `Q*` and density-ratio realizability; hard gap; different data-functional assumptions. | Uniform-gap endpoint is not new in general. No positive-IBE curve. |
| Wang–Cui–Du (NeurIPS 2022) | In tabular offline RL, a positive `Q*` gap improves single-policy-coverage sample complexity from quadratic to linear in target accuracy; a stronger uniform optimal-policy coverage condition gives accuracy-independent identification, with near-matching lower bounds. | Tabular state-action density coverage and statistical-error analysis, not anchor IBE. | The uniform-gap/sample-complexity story is occupied; it is not I03's missing sequential novelty. |
| Uehara–Kallus–Lee–Sun (NeurIPS 2023) | Assumption 7 is a soft margin under the optimal occupancy. Theorem 5 uses it to convert an `L2` `Q*` estimate into a PAC result under single-policy/density coverage. | Realizability of `Q*` and a Lagrange multiplier, `L2` estimation, and density-ratio partial coverage. | Closest forward neighbor. It demonstrates a soft optimal-occupancy margin with partial coverage, but not feature-mean coverage or uniform IBE. |
| Liu–Snyder–Wei (arXiv 2026 v2) | Decision-estimation decomposition/`Ordec` recovers value-gap and regularized regimes and adds a curved-decision-boundary condition; it adapts to an unknown gap. | `Q*` approximation/realizability framework plus separate estimation-error conditions; no positive anchor-IBE exponent. | No exact subsumption, but a generic decision-boundary story now needs a sharply different IBE theorem to clear the ICLR bar. |
| Audibert–Tsybakov (Annals of Statistics 2007) | Plug-in classification under a low-noise/margin condition obtains fast and minimax lower rates by converting regression-function error into excess decision risk. | One-step supervised classification with direct regression estimation. | Establishes the H=1 ancestor; stagewise reuse is not new sequential structure. |

### Exact difference and materiality

No inspected theorem directly proves
`epsilon_BE^((alpha+1)/(alpha+2))` under the frozen anchor tuple and
feature-mean coverage assumptions. Therefore the fatal finding is not direct
prior-work subsumption. The exact proposed difference is material only if uniform
IBE and mean coverage can supply the missing local error control. Section 4 shows
they do not supply it through the proposed mechanism.

## 4. Localization Gate

### 4.1 What the margin term actually controls

The condition

`P_{X_h~d_h^{pi*}}(0<g_h(X_h)<=t) <= K t^alpha`

controls the mass of near-ties under one optimal occupancy. To produce a term
`K sigma^(alpha+1)`, a proof must also establish that action mistakes occur only
where the true gap is `O(sigma)`. That implication requires a pointwise or local
action-difference error bound of order `sigma` on the relevant states.

Hu–Kallus–Uehara make precisely this interface explicit: their basic theorem
starts from pointwise `Q*` error; their `L_p` versions require concentrability
that transfers estimation error to state-action distributions along the relevant
policy. Uehara et al. similarly start from an `L2` `Q*` estimator plus
density-ratio partial coverage.

### 4.2 What the frozen baseline controls instead

The anchor baseline supplies:

- a uniform approximation of each max-backup by *some* linear function, with
  error `epsilon_BE/2`;
- coverage only of the stagewise **mean feature vector** of one optimal policy.

It does not supply:

- a pointwise estimate of `Q*` or its action gaps;
- statewise or actionwise coverage on the near-tie set;
- an `L_p` transfer inequality from the tuple distribution to
  `d_h^{pi*}` paired with competing actions;
- coverage of occupancies generated by the learner's smoothed/greedy policies.

The anchor's `epsilon_BE/sigma` term occurs when differentiating a smoothed
max-backup uniformly over the full backup-parameter box. This step precedes
comparison with the covered optimal mean. A margin condition on the true
optimal-action gap does not bound the derivative of arbitrary parameter-box max
envelopes and therefore cannot replace that loss by localizing optimal states.

Family B in the shared exact-fork audit gives a finite exact illustration. Its
optimal mean is covered, but a hidden context-action checkerboard has Bellman
approximation error exactly equal to its amplitude. Mean cancellation does not
turn that conditional error into a pointwise guarantee; the uniform IBE audit,
not the margin mass, is the controlling constraint.

### 4.3 Fatal conclusion

The decomposition used to derive I03 is ordered incorrectly for the frozen
setting: it assumes a local decision-error scale `sigma` before the available
information can establish such a scale. The mean-coverage statistic controls one
linear expectation and cannot bound the event on which the learned and optimal
actions disagree.

This triggers the preregistered fatal condition:

> frozen mean coverage is insufficient to perform the required localization.

It also triggers the closely related condition that the known way to make the
margin operate requires stronger state-action/density coverage.

## 5. H=1 and Endpoint Checks

These checks are recorded for diagnosis; they are not needed to rescue or
re-kill the idea after the fatal gate.

- At `H=1`, exact linear terminal rewards make the anchor positive IBE mechanism
  disappear. If one instead supplies an estimated score with pointwise error
  `delta`, the standard plug-in calculation gives excess decision loss of order
  `K delta^(alpha+1)`. This is the known classification/policy-learning
  mechanism, not I03's `(alpha+1)/(alpha+2)` curve.
- At a uniform positive gap, Chen–Jiang and Wang–Cui–Du already show that gap
  structure can sharply improve offline learning under their stronger
  representation/coverage assumptions. A uniform-gap corollary alone is below
  I03's minimum bar.
- The optimal-occupancy margin may validly appear as an unknown instance
  parameter in an adaptive bound; ignorance of `(K,alpha)` is not by itself
  fatal. The fatal issue is that the learner has no data-supported local error
  quantity to which the parameter can be applied.

## 6. Matching-Lower Feasibility

The lower target must retain a covered globally optimal policy for every fixed
`alpha` and produce the same IBE exponent. That program already contains the
unresolved exact-setting lower problem at `alpha=0` and additionally needs a
controlled distribution of near-tie states. The three exact-fork constructions
show the current mechanisms fail by optimality/coverage, uniform IBE, or
stagewise coverage before a gap distribution can be tuned.

No fourth concrete family, finite reduction, or primary lower theorem supplies
the needed conjunction. Under the frozen protocol this is independent negative
evidence: even without the localization fatality, the matching-lower program is
not currently credible enough to advance.

## 7. Collision and Reviewer Audit

- **Closest theorem:** Hu–Kallus–Uehara for margin-to-regret conversion; Uehara et
  al. for soft margin plus partial coverage; Liu–Snyder–Wei for a general
  decision-boundary coefficient.
- **Exact difference:** anchor unsquared uniform IBE plus only feature-mean
  coverage.
- **Is the difference material?** Yes, but the audit shows it removes the local
  estimation interface on which existing margin results depend.
- **Strongest Reviewer 2 attack:** “The exponent is obtained by optimizing a
  smoothing threshold; all real margin work is delegated to a localization
  inequality that your assumptions cannot state or estimate.”
- **Structural explanation required for ICLR:** a new observable IBE-specific
  local error measure valid under mean coverage, plus a matching lower family.
  Neither exists under the frozen card.
- **Distance to minimum bar:** fatal, not a matter of score uncertainty.

## 8. Work Stopped by Protocol

After the localization fatal gate, no I03 enumerator, additional margin
parameter, weakened upper theorem, or lower-bound search was created. Retaining
only a known soft-margin upper under stronger density/state-action coverage would
change the theorem identity and remain below the ICLR minimum bar.
