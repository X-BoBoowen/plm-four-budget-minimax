# Unified assumption ledger

## A1 — Bounded envelope scale
Assumption: \(B_0\ge3\), with authoritative almost-sure bounds on treatment, treatment residual, and outcome quantities.  
Used by: K3-R1 and every native lower kernel; K5 boundary theorem.  
All strata: meaningful; it creates E and S through comparison with \(v_-\).  
Removable: not by the present proof.  
Near boundary: forces saturation at \(v_-=B_0^2\).  
Source model: the project freezes an enlarged bounded model; comparison papers use related but not identical normalizations.  
ML meaning: black-box nuisance errors are studied under controlled tails rather than unbounded robustness.

## A2 — Conditional treatment variance envelope
Assumption: \(0<v_-\le v_+\), with \(v_-\le\mathbb E[u^2\mid X]\le v_+\).  
Used by: all upper/lower components.  
All strata: E is inconsistent, I has slack, S identifies the propensity.  
Removable: a zero lower variance would require a different weak-identification theory.  
Near boundary: lower constants can degenerate as \(v_-\uparrow B_0^2\).  
Source model: related variance conditions occur in the closest work, but exact ranges must be compared theorem by theorem.  
ML meaning: overlap/noise geometry controls whether nuisance errors can interact.

## A3 — Four fixed known budgets
Assumption: \((a,s,b,t)\in[0,1]^4\) are public radii/approximation budgets.  
Used by: selector and all rate statements.  
All strata: meaningful, though irrelevant to the S rate.  
Removable: unknown-budget adaptation is not proved.  
Near boundary: budget boundaries are included.  
Source model: finer than the shared-stochastic-scale formulations in closest work.  
ML meaning: separates learner quality in the two nuisance directions and deterministic versus stochastic errors.

## A4 — Public M1 representations
Assumption: each public nuisance class has a known countable pointwise-dense Borel representation.  
Used by: K3-R1 measurable fitting and selection; native lower families are certified within the same interface.  
All strata: formally meaningful; S does not need nuisance learning.  
Removable: possibly via a different measurability formalization, not here.  
Boundary: no special change.  
Source model: a project formalization of black-box public classes.  
ML meaning: makes the information available to an arbitrary learner explicit.

## A5 — Arbitrary Borel estimator and public selector
Assumption: the minimax infimum ranges over all Borel rules depending on public inputs and data.  
Used by: Q1 and upper construction.  
All strata: yes.  
Removable: replacing it with efficient algorithms would be a different theorem.  
Source model: information-theoretic.  
ML meaning: characterizes statistical possibility without claiming computational tractability.

## A6 — Expected absolute loss
Assumption: risk is expected \(L_1\) error for \(\beta\).  
Used by: every component and both boundary bounds.  
All strata: yes.  
Removable: other losses require conversion or new proofs.  
Source model: matches the principal closest minimax statements.  
ML meaning: robust scalar estimation accuracy.

## A7 — Paired \(2n\)-sample convention
Assumption: the learner receives \(N=2n\) iid tuples.  
Used by: sample splitting/selection and every lower testing experiment.  
All strata: yes.  
Removable: constants and some construction details would change.  
ML meaning: cleanly separates nuisance fitting from evaluation without hiding sample reuse.

## A8 — Authoritative nonempty-public-pair convention
Assumption: the outer supremum ranges only over public pairs admitting at least one compatible law.  
Used by: Q1, all lower witnesses, and saturation upper.  
All strata: E has no experiment and is handled separately.  
Removable: no; otherwise formal empty-set values obscure the statistical statement.  
ML meaning: only feasible learning problems are compared.

## Explicit nonclaims

No unknown-budget adaptation, polynomial-time guarantee, practical dominance, universal constants across \(rho\), high-probability bound, or empirical superiority is asserted.

