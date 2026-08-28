> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B Upper Selector Validation K1 — Hostile Reviewer-2 Audit

## Scope and credit

This is an internal adversarial proof audit, not a human review and not a
submission-readiness assessment. The consultant report remains external AI
evidence with zero human credit.

## Reject-level attacks

### 1. “The old R3 DAG already had an `eta`, so there is no gap.”

Rejected. The old record uses different envelopes and a different `c_rad`
field, is absent from Candidate-C6-R1, and does not resolve the Candidate's
reuse of the same symbol as a proof slack sent to zero. A self-contained
theorem proof must bind its estimator in the controlling source.

### 2. “`K_d=8` is too small because earlier rounds selected a huge `K_d`.”

The earlier magnitude was a conservative symbolic construction, not a proved
lower requirement. In the current B.12--B.30 replay, `K_d` is used below only
to secure `d>=K_d r` and `lambda<=1/16`, and above only through
`d<=K_d(base)`. With `K_lambda=1` and `vartheta=B_pi/8`, `K_d=8` gives
`d>=8r` and `lambda<=1/64`. No remaining line requires a larger value.

### 3. “`C_rad` hides a backward dependence on the selector proof.”

The repaired DAG defines the joint radius directly from the orthogonal
identity and (A.1), then chooses primitive process constants, then `C_rad`,
then tuning. `K_7,...,K_13,C_O,C_R` occur strictly later. No downstream
constant enters `C_J,K_{1,*},C_rad,K_d,K_lambda`, or `vartheta`.

### 4. “The empirical event is illegal because the fitted truth-error is not
in a difference class.”

Direct substitution would indeed be illegal. The repair splits the truth
error into a represented fitted difference, covered uniformly before fitting,
and a deterministic truth comparator, covered by Bernstein. This is the
necessary mechanism.

### 5. “Sending comparator slack to zero silently intersects infinitely many
events.”

This attack defeats the consultant's literal “enlarge one event” wording. The
certified repair does not intersect those events. It proves for every slack a
tail inequality with the same failure probability and passes to zero via
continuity of scalar tail events. The integration spec makes this explicit.

### 6. “Cap-active cases lose the empirical radius.”

For O, `|hat pi-pi_0|<=B_pi=d_pi` pointwise when the cap is active. For R,
`|hat beta_0 hat pi+hat mu-m_0|<=B_all=d_all`. Inactive cases use the repaired
empirical radii; equality satisfies both. No open-boundary argument is used.

### 7. “The all-zero treatment sample makes the normalization chart empty.”

Correct, and the current prose is incomplete. The repair explicitly sets both
`hat a` and the O raw output to zero on that Borel event. Its probability is
at most `exp(-n v_-/B_0^2)`, and clipping limits its expected loss contribution
to a fixed multiple of `n^{-1/2}`.

### 8. “Raw-to-clipped notation changes the tail inequality.”

Projection onto `[-3,3]` is nonexpansive relative to every legal target.
Defining clipped branch outputs immediately after raw outputs makes B.18 and
B.29 valid with the unadorned symbols. Exclusive indicators make branchwise
clipping identical to final clipping.

### 9. “The repair secretly supplies a population oracle.”

No comparator or good event enters the algorithm. Estimator tuning depends
only on fixed `rho`; branch selection depends on public budgets; fits and edits
use represented evaluations and data. Population comparators remain
law-specific proof witnesses after the estimator has been fixed.

### 10. “Extreme legal `rho` destroys uniformity.”

As `c_rad` or `v_-` decreases, or `B_G` decreases while positive,
`C_rad`, `delta_rho^{-1}`, or the zero-sample constant may diverge. The theorem
is pointwise in fixed `rho` and explicitly disclaims uniformity at those
boundaries. Every constant remains finite for each legal fixed tuple.

## Strongest remaining integration risk

Terminal A certifies a bounded repair specification, not the current
Candidate text. The highest-risk implementation error would be to copy the
consultant's common-event language and thereby reintroduce an unjustified
infinite comparator-event intersection. The second risk is allowing a later
generic “finite maximum” to retune `K_d,K_lambda,vartheta_rho`, or `C_rad`.
Both are made mutation-level prohibitions in the integration spec.

## Reviewer-2 verdict

The consultant package is not correct verbatim, but its central repair is
valid after the event-limit correction and explicit DAG. No attack forces a
new assumption, rate, quantifier, learner input, or theorem-field restriction.

