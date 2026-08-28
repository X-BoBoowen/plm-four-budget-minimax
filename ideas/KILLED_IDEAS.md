# Killed Ideas

Formal Idea Generation began for G07 on 2026-08-08. Seven was the generation target, not a survival quota. The following complete cards failed before Tournament admission; no replacement ideas were generated.

## G07-I05 — Optimal-Policy Disagreement Modulus

- **Disposition:** `FAILED AT GENERATION`
- **Date:** 2026-08-08
- **Failed gates:** preliminary collision check; noncircular characterization; ICLR minimum bar.
- **Reason:** the useful value-weighted compatible-model disagreement object is substantively captured by Liu--Snyder--Wei's 2026 offline robust decision-estimation coefficient (`Ordec`), which already formulates a policy-versus-model game over a confidence set and separates robust decision complexity from estimation error. Removing value weights avoids literal equivalence but makes the statistic unable to distinguish harmless ties/tiny gaps from real regret. Adding the weights back makes the proposal close to the final decision loss and the existing coefficient.
- **Why it was not repaired:** changing action-set disagreement to a gap-weighted version would be a reparameterization, not a distinct mathematical program.
- **Revival condition:** a provably inequivalent coefficient that yields a sharper low-IBE/feature-mean minimax characterization than Ordec, with a noncircular matching upper/lower theorem.

## G07-I07 — Information-versus-Polynomial-Time Optimality

- **Disposition:** `FAILED AT GENERATION`
- **Date:** 2026-08-08
- **Failed gates:** credible hardness basis; known-results consistency; assumption realism; ICLR minimum bar.
- **Reason:** the complexity model can be stated cleanly, but no known reduction or oracle barrier was found that preserves all of: fixed offline tuples, unsquared low uniform IBE, a globally optimal comparator with bounded feature-mean coverage, and no simulator/extra queries. Kane--Liu--Lovett--Mahajan and Liu et al. establish genuine computational hardness for linear RL, but their interactive/query information model and exact optimal-value realizability do not transfer to this frozen baseline. At `epsilon_BE=0`, the anchor already has a polynomial-time offline learner, so generic exact-realizability hardness cannot be imported unchanged.
- **Why it was not retained as high risk:** hardness by analogy is precisely the unsupported speculation excluded by the Phase-2 instructions.
- **Revival condition:** an explicit reduction, cryptographic construction or oracle barrier with field-by-field verification of the frozen IBE, data, coverage and optimality assumptions, plus a polynomial-sample exhaustive learner.

## Current count

- Complete cards generated: 7.
- Failed at generation: 2.
- Killed in Phase 3A Round 1: 3.
- Demoted/parked in Phase 3A Round 1: 1.
- Advanced to the Final Tournament in Phase 3A: 1; parked against the null
  option in Phase 3B: 1.
- Replacement/filler ideas: 0.

## Phase 3B non-kill terminal registry

### G07-I01 — One-Sided Optimality Certificates

- **Disposition:** `PARK I01 AND RETURN TO FRONTIER MAPPING`
- **Date:** 2026-08-09
- **Why this is recorded here but not killed:** the compatible-class and
  coherent-selector quantifiers admit a consistent population statement, and
  no certified exact-baseline counterexample or direct prior-work theorem was
  found.  The idea nevertheless fails the frozen selection gates because all
  three routes stop at the same cross-model transition/occupancy implication
  and every present algorithm hides an ungranted oracle.
- **Re-entry condition:** a transition-ambiguous one-sided lemma beyond the
  reward-only base case, without cross-policy coverage, together with a finite
  tuple-defined polynomial optimization interface.  Additional negative search
  alone is insufficient.

G07-I02 remains `DEMOTE / PARK`; it is not a Phase 3B death and no I02 proof
audit was authorized.

## G07-I03 — Optimal-Action Margin Exponent

- **Disposition:** `KILL — PHASE 3A`
- **Date:** 2026-08-08
- **Failed frozen gates:** feature-mean coverage is insufficient for the
  required localization; the margin mechanism needs stronger local
  pointwise/`L2` error or state-action/density coverage; no credible matching
  lower program remains.
- **Exact diagnosis:** minimizing
  `epsilon/sigma + K sigma^(alpha+1)` already yields exponent
  `(alpha+1)/(alpha+2)`.  The new content would have to be an IBE-specific
  localization inequality, but the anchor tuple controls an optimal feature
  mean rather than the local action-disagreement event.
- **Collision context:** existing offline-RL margin/gap and plug-in results
  supply localization through materially stronger or different interfaces.
  A generic margin upper is below the card's frozen ICLR bar.
- **Why it was not repaired:** adding pointwise `Q*` control, density-ratio
  realizability, or state-action coverage changes the frozen theorem identity.
- **Revival condition:** a new ID with an observable mean-coverage-compatible
  local error object and a feasible matching lower, followed by fresh generation
  and collision gates.

## G07-I04 — Optimal-Occupancy Transversality Boundary

- **Disposition:** `KILL — PHASE 3A`
- **Date:** 2026-08-08
- **Failed frozen gates:** the parameter omits covariance scale; zero
  `kappa` is not necessary for hardness; positive `kappa` is not sufficient for
  linear robustness; the true occupancy body is unavailable to the learner.
- **Exact diagnosis:** a flat harmless optimal face has `kappa=0` but identically
  zero regret, while a positive-angle class can hold `kappa` fixed as the data
  covariance eigenvalue tends to zero.  Projection angle and statistical scale
  are different quantities.
- **Why it was not repaired:** quotienting ties, covariance weighting, and
  constructing an observable occupancy outer set would define a materially new
  object, and the surviving statement would at best be a one-way strengthened
  local-coverage condition.
- **Revival condition:** a new ID whose tie-quotiented, covariance-weighted
  modulus is computable from frozen information and admits both necessity and
  sufficiency evidence.

## G07-I06 — Approximate-Optimality Exponent Interpolation

- **Disposition:** `KILL — PHASE 3A; ORIGINAL ID RETIRED`
- **Date:** 2026-08-08
- **Failed frozen gates:** the geometric mean is endpoint interpolation without
  a structural inequality; global `Delta` does not control local advantage
  ambiguity; no credible matching lower survives reward-scaling, rare-branch,
  mixture, and exact-fork checks.
- **Exact diagnosis:** arbitrarily small global comparator loss can coexist with
  a unit local advantage on a rare state.  Rare-branch and mixture constructions
  scale value separation linearly while uniform IBE remains a local supremum;
  reward scaling does not preserve the full anchor backup-parameter box in the
  needed way.
- **Scope of death:** the audit did not prove a discontinuity theorem or an
  arbitrarily-small-positive-`Delta` square-root lower.  It killed the frozen
  formula `sqrt(epsilon_BE(epsilon_BE+Delta))` as a viable current program.
- **Why it was not repaired:** `anchor bound + Delta`, a threshold conjecture,
  or discontinuity at zero is not the same theorem.  The PI's no-drift rule
  requires any such program to receive a new ID.
- **Revival condition:** none under G07-I06.  A distinct discontinuity idea must
  restart generation, consistency, collision, distinctness, and ICLR-bar gates.

## Phase 2R6 reverse-theorem generation deaths

The Round-6 protocol generated ten raw sketches and retained one unranked
Program Card.  The following nine sketches are closed at generation; death
creates no replacement right.

| Raw ID | Descriptor | Terminal generation reason |
|---|---|---|
| R6-RS02 | optimizer/update boundary for neural collapse | current ICLR-2026 work owns the optimizer-dependent NC0/decay-coupling explanation; remaining generalization is incremental or requires full adaptive-state dynamics |
| R6-RS03 | curvature-transported continual forgetting | exact microcosm is standard ordered dynamics, nonlinear target needs a second bridge, and object reopens forbidden R2-G03 |
| R6-RS04 | verifier tail-retention boundary | direct 2026 collision proves biased selection precipitates power-law diversity collapse |
| R6-RS05 | label-budget TTA adaptation/stopping | active TTA and adaptive monitoring occupy the interface; joint claim needs two independent advances |
| R6-RS06 | unlabeled function-calibrated merging | scarce-unlabeled multi-teacher KL merging is directly adjacent; downstream risk remains unidentified without a second theorem |
| R6-RS07 | LoRA rank--scale feature-learning boundary | current stability/feature-learning theory occupies the mechanism; rank-one kernel cannot decide the nonlinear target |
| R6-RS08 | SAE intervention-equivalence | bounded cone calculation is standard; nonlinear control lift is an independent second breakthrough |
| R6-RS09 | randomized intervention rank for performative prediction | randomization/bandit identification is crowded and the formulation reopens R3-S04 |
| R6-RS10 | conformal validity--informativeness boundary | common-access finite case is standard robust testing; informative-shift regimes are already occupied |

All deaths are `FAILED AT GENERATION`.  None is ranked, parked for silent reuse,
or eligible for a Round-6 kernel.  Detailed gates and source comparisons are in
`programs/round6/GENERATION_KILLS.md` and
`literature/round6/PRELIMINARY_COLLISION.md`.

## R6-P01 — Preconditioned spectral scaling boundary

- **Disposition:** `KILL R6-P01 — KERNEL NOT REPRESENTATIVE`.
- **Date:** 2026-08-09.
- **Phase:** Phase 3R6 dedicated Program Tournament.
- **First fatal gate:** Gate 2, after Gate 0 exact-object repair and Gate 1 vertical collision audit.
- **Exact diagnosis:** the literal K2 has a nonzero empirical/population commutator, but its fixed two-block covariance has only two bounded population atoms and two block source energies. It cannot instantiate the regular-varying covariance/source low edge that defines the paper target. Its nominal exponent-change pair writes the new index into `p(λ)=λ^{-q}`; its honest prefactor pair is a standard time rescaling.
- **Why no repair was allowed:** adding regular-varying spectral arrays inside growing blocks removes the finite two-block kernel and requires the full hard-edge source/test-bimeasure theorem. A positive original-K2 result would still require an independent universality/representation lift and therefore would not change research allocation.
- **Collision context:** no direct full-theorem collision was established, but K1 and all scalar spectral/Tauberian transfer are standard; preconditioner-dependent rates, source alignment, random-feature deterministic equivalents, anisotropic local laws and GCV risk estimation all have close prior lineages.
- **Scope:** this death does not deny the phenomenon. It closes this frozen Program because it lacks a bounded, two-sided, representative proof kernel. The ID cannot be renamed or silently repaired.
- **Revival condition:** none under `R6-P01`. Any materially different paper-level formulation must wait for PI-authorized reverse-theorem synthesis and pass generation, collision, one-bridge and kernel gates under a new ID.

## Phase 1R7 formal mapping deaths (not generated Ideas)

**Date:** 2026-08-09. These are theorem-tension records closed at their first
fatal mapping gate. They were never Program Cards, received no scientific or
novelty credit, and create no replacement right.

| Mapping ID | Formal disposition | First fatal reason |
|---|---|---|
| R7-T01 | `FALSE TENSION / ACCESS MISMATCH` | vector-field guidance and source-distribution modification use different access |
| R7-T02 | `FALSE TENSION / ACCESS MISMATCH` | attention-only and MLP/multi-head claims do not share architecture/exactness quantifiers |
| R7-T03 | `HISTORICAL REOPENING` | forbidden optimizer-dependent scaling mechanism |
| R7-T04 | `DIRECT COLLISION` | the ICLR-2026 source already proves the high-probability obstruction |
| R7-T05 | `HISTORICAL REOPENING` | universal minimal-history mechanism is closed under R2-G02 |
| R7-T06 | `OBJECT INVALID / NONOBSERVABLE` | selector depends on unavailable population likelihood/conditional-risk quantities |
| R7-T07 | `DIRECT COLLISION` | ICLR-2024 already proves stable and universally expressive graph positional encoding |
| R7-T08 | `NONREPRESENTATIVE MICROCOSM` | a local finite family cannot decide the global class-existence DP question |
| R7-T11 | `DOUBLE/MULTIPLE BREAKTHROUGH` | information allocation does not contain learned representation/optimization |
| R7-T12 | `FALSE TENSION / ACCESS MISMATCH` | internal reasoning compute and environmental interaction reveal different information |
| R7-T13 | `FALSE TENSION / ACCESS MISMATCH` | general-game hardness and structured-mechanism efficiency use different encoded classes |
| R7-T14 | `BELOW PAPER-THEOREM FLOOR` | isolated logarithmic-factor private-experts residual |

The authoritative diagnoses and reopening boundaries are in
`programs/round7/frontier/MAPPING_KILLS.md`. `R7-G01` and `R7-G02` are absent
from this death ledger because they are unranked map survivors only; neither is
an approved Idea or Program.

## Phase 2R7 synthesis deaths

**Date:** 2026-08-09. Deaths create no replacement rights.

| ID | Disposition | First fatal reason |
|---|---|---|
| `G01-U` | `FAILED AT GENERATION` | universal inverse-compression lemma restated the whole open upper; failure would not certify a lower, and a special-class upper is below bar |
| `G01-L` | `FAILED AT GENERATION` | possible parity/communication lower lacked a meaningful same-interface positive regime; supplying one is a second independent structural breakthrough |
| `G01-C` | `FAILED AT GENERATION` | proposed deletion-response parameter was the answer table/one-way communication row complexity and therefore circular |
| `G02-U/L/C` merged fork | `KILL — NONREPRESENTATIVE/ONE-SIDED KERNEL AND DOUBLE-BREAKTHROUGH STACK` | no finite completeness theorem forces either a robust certificate or a legal hard tree; tree-to-score extraction and the finite-VC quantitative relation/hardness compilation are separate unresolved implications |

`R7-G01` and `R7-G02` now have no surviving Phase 2R7 Program. This does not
reclassify the source open problems as solved or unimportant. It closes the
present synthesis formulations under the frozen source, kernel and paper bars.
