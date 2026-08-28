# Round-7 Preliminary Composition-Collision Audit

This audit applies only after M0--M5.  It is preliminary and cannot confer
novelty.  Exact permitted non-hit wording is used below.

## R7-G01 — central exact learning--unlearning memory

### Closest theorem lineage

1. Cherapanamjeri et al. (COLT 2025): central lower in terms of eluder
   dimension; ticketed star-number upper; bounded-deletion hollow-star upper;
   version-space compression necessity; white-box ERM reduction.
2. Ghazi et al. (COLT 2023): ticketed learning--unlearning, a different storage
   interface.
3. Stability and certified-unlearning lines: approximate output-distribution
   guarantees and optimization/retraining cost, not exact central retained bits
   for arbitrary deletions.
4. Sample compression and dynamic data structures: method ancestors, but no
   inspected theorem automatically maintains the exact version-space/ERM answer
   after every deletion with the proposed class-dependent memory control.

### Standard-composition test

- **Eluder lower + ticketed upper:** invalid; sample-specific tickets contain
  information absent from central memory.
- **Sample compression + ordinary ERM:** invalid as a routine lemma; deleting a
  compression point can require recovering information discarded from the
  original sample.
- **Bounded deletion + doubling:** invalid; arbitrary deletion size is a native
  quantifier and the state cannot be rebuilt from deleted data.
- **Dynamic exact dictionary + ERM:** stores the dataset or requires an
  application-specific dynamic summary; it does not supply the class
  characterization for free.

**M6 disposition:**
`NO DIRECT COLLISION LOCATED — ZERO NOVELTY CREDIT`.

Residual risk is medium-high: a dynamic sample-compression or communication
theorem outside the inspected ML lineage may make the bridge standard.  This
must be attacked before any Program generation.

## R7-G02 — adaptive, unknown-marginal sequential abstention

### Closest theorem lineage

1. Goel et al. (NeurIPS 2023): known clean marginal supports all finite-VC
   classes; unknown marginal supports selected class families.
2. Yu--Blanchard (COLT 2026): unknown marginal, general finite VC against an
   oblivious injector; adaptive positive result under an additional finite
   reduction-type dimension.
3. Edelman--Goel (2026): unknown-marginal `Omega(sqrt(T))` lower already for a
   VC-one class; robust-witness/inference/certificate dimensions yield
   structured sublinear rates, including planar halfspaces.
4. Smoothed online learning and robust inference: adaptive-to-oblivious
   reductions require smoothness/distributional access or feedback assumptions
   not present in the clean-label injection model.

### Standard-composition test

- **Oblivious general-VC upper + martingale conditioning:** not routine; an
  adaptive injector conditions future contaminated points on the learner's
  state, invalidating the fixed-sequence reduction used by the oblivious proof.
- **Known-marginal upper + online marginal estimation:** not routine under
  unbounded injections because the learner cannot identify clean rounds.
- **VC-1 lower + direct product:** does not imply linear error or characterize
  all finite-VC classes; it only fixes a polynomial rate floor.
- **Certificate-dimension upper + finite VC:** no inspected theorem proves that
  finite VC forces finite/useful certificate dimension.  Assuming it would beg
  the central structural question.

**M6 disposition:**
`NO DIRECT COLLISION LOCATED — ZERO NOVELTY CREDIT`.

Residual risk is high: the very recent certificate-dimension work may contain
an equivalent characterization in an appendix or be rapidly extended.  The gap
survives mapping because its exact all-finite-VC adaptive cell remains explicit,
not because search failed.

## Pairwise composition check

No theorem composition crosses the two gaps: dynamic deletion state and
adaptive abstention certificates use different sigma-fields, targets and
lower-bound games.  They are not one compression idea with two applications.
