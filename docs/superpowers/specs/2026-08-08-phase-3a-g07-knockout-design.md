# Phase 3A G07 Knockout Tournament Design

## 1. Objective and Scope

Phase 3A is a preregistered knockout round for G07-I01, G07-I02, G07-I03,
G07-I04, and G07-I06. Its purpose is to eliminate theorem statements that fail
their cheapest decisive test, not to preserve a balanced portfolio. At most
three ideas may advance; zero is an admissible outcome.

This phase does not rank a champion, enter Phase 3B, attempt a complete proof,
run research experiments, or draft a paper. A surviving idea is only a
final-tournament input.

## 2. Approved Research Architecture

The approved method is **analysis-led, exact enumeration on demand**:

1. Freeze the round protocol, the G07 dependency graph, and explicit
   `KILL` / `DEMOTE / PARK` / `ADVANCE TO FINAL TOURNAMENT` conditions for all
   five candidates.
2. Record SHA-256 digests, freeze time, and freeze status in
   `DECISION_LOG.md` before observing any Phase 3A probe output, searching for
   new literature, or implementing an enumerator.
3. Audit the I01/I02 exact-setting fork with three small-family constructions,
   reporting every required residual and the first broken constraint.
4. Audit I03 by theorem-level collision and logical gates first; stop after the
   first fatal gate.
5. Audit I04 using five explicit small classes while separating occupancy span,
   covariance scale, and standard coverage notions.
6. Attack I06's geometric-mean formula directly and enforce theorem-identity
   discipline if it fails.
7. Apply fatal gates before scoring. Score only eligible survivors and advance
   no more than three.
8. Update the pool, ranking, killed-idea record, decision log, and finally the
   project state.

## 3. Freeze and Amendment Discipline

`ROUND1_PROTOCOL.md` and `G07_DEPENDENCY_GRAPH.md` become immutable once their
digests are entered in `DECISION_LOG.md`. The decision-log entry must include an
ISO-8601 time with timezone, each file's SHA-256, and status `FROZEN BEFORE
OBSERVATION`.

No frozen rule may be overwritten. A necessary correction must be appended as
an amendment to the affected file and to `DECISION_LOG.md`, stating:

- the exact correction;
- the reason;
- the amendment time;
- whether any Phase 3A probe result or new literature-search result had already
  been observed;
- the new SHA-256.

An amendment cannot retroactively rescue an idea from a preregistered fatal
gate.

## 4. Evidence and Exactness Policy

Every computational or algebraic claim must carry one of four labels:

1. **Exact symbolic result** — established by algebra or by exhaustive checking
   of a proved finite set.
2. **Certified rational bound** — all inputs and inequalities are rational and
   the output is a one-sided certificate, but the underlying optimum need not
   have been solved symbolically.
3. **Floating-point estimate** — numerical evidence with tolerances; never a
   proof of feasibility or infeasibility.
4. **Search non-result** — no witness was found in the searched class; never a
   proof that the constraint holds or the witness does not exist.

Rational coordinates do not make continuous optimization exact. A finite check
may be called exact only after proving that the target is attained on a finite
set of vertices, deterministic policies, or piecewise-linear cells. Otherwise
the result must be a certified one-sided bound or a heuristic estimate. A grid
search is never exact, and failure to find a violation is never reported as
constraint satisfaction.

## 5. Candidate-Specific Decisive Work

### I01/I02: exact-setting fork

The shared audit examines H=2 or H=3, low-dimensional families with bounded
linear rewards, valid transitions, anchor-format offline data, uniform IBE,
global optimality, constant mean-feature coverage, infinite-sample
observational equivalence, and a common-policy value separation. It must attempt
three mechanisms: paired latent states with opposite directions,
initial-context/mixture cancellation, and stagewise cancellation.

For every attempted instance, the report separately gives the optimality,
coverage, IBE, observational-distance, and value-separation residuals, plus
dimension/horizon/action scaling. A family failure records the first broken
constraint. A possible lower-bound witness may only be labelled
`COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT` after every constraint has an
independent certificate. No witness found is only a search non-result and does
not prove I01.

I01 and I02 are different research programs even though they address opposite
answers: I01 requires a one-sided optimality object that converts mean coverage
into a linear misspecification control; I02 requires a new mean-cancelled,
globally optimal indistinguishable family. Neither is represented merely as
the negation of the other.

### I03: margin-adaptive exponent

The audit first checks whether the claimed exponent is only the calculus
optimization of `epsilon/sigma + K sigma^(alpha+1)`, whether that decomposition
is valid before the anchor proof's mean-coverage localization bottleneck, and
whether the theorem collides with H=1 plug-in classification, uniform-gap
offline-RL results, or adjacent margin analyses. It also checks whether a
margin condition under an unknown optimal occupancy is observable and whether
a matching lower-bound route is minimally credible. One fatal gate ends I03
work; no balancing code is created.

### I04: occupancy transversality

The audit evaluates the proposed `kappa_*(r)` in five explicit classes: full
local coverage, anchor-lower-like geometry, mean-cancelled geometry, a flat
optimal face with ties, and positive transversality with incomplete or
ill-scaled covariance. Each result distinguishes exact symbolic values,
certified rational bounds, and floating estimates.

The audit compares `kappa_*(r)` with anchor mean coverage, feature covariance,
density ratios, metric regularity/error bounds, and occupancy-set geometry. It
must test both sufficiency and necessity, including covariance rescaling at
fixed data span. Projection angle alone is insufficient because statistical
identifiability depends on covariance scale as well as span.

### I06: approximately optimal interpolation

The audit attacks
`sqrt(epsilon_BE (epsilon_BE + Delta))` before attempting a proof. It tests
whether the formula has a structural derivation rather than endpoint fitting;
whether reward scaling, rare branches, or mixture constructions preserve
square-root hardness at arbitrarily small positive `Delta`; whether a single
global `Delta` controls local ambiguity; whether quantification over all
comparators with the same `Delta` and coverage is coherent; and whether knowing
`Delta` changes learnability.

If the geometric-mean statement fails a fatal gate, G07-I06 is killed under the
same ID. A discontinuity or threshold theorem is a different research idea and
cannot inherit I06's place or advance in this round; it would require a new ID
and fresh generation, collision, and consistency gates.

## 6. Programming Policy

Programs are optional and may be written only if they can decide a preregistered
gate more reliably than the analytic audit. Before any enumerator implementation,
tests must be written for:

- a known feasible instance;
- a known infeasible or constraint-violating instance;
- rational-versus-floating-point consistency;
- complete residual-field output.

Only after those tests fail for the intended missing implementation may the
minimal enumerator be added. Solver failure, timeout, and numerical instability
are reported as tool failures, never as mathematical infeasibility. Any finite
policy enumeration must state why deterministic policies suffice; any vertex or
cell enumeration must prove the finite reduction.

## 7. Literature and Collision Policy

New searching begins only after freeze. The search uses primary sources and
targets theorem-level equivalence, assumptions, quantifiers, and rates rather
than title similarity. New references enter `references.bib` only after
field-level verification; search queries and negative search outcomes enter
`SOURCE_LEDGER.md`. A prior-work collision is a fatal gate when it subsumes the
candidate under equal or weaker assumptions.

## 8. Outputs and Decision Rule

The required outputs are:

- `ideas/tournament/ROUND1_PROTOCOL.md`
- `ideas/tournament/G07_DEPENDENCY_GRAPH.md`
- `ideas/tournament/ROUND1_RESULTS.md`
- four candidate-audit files under `ideas/tournament/probes/`
- a validation README and, only if justified, tested code and outputs under
  `validation/sanity_checks/g07_tournament/`
- synchronized updates to the idea pool, ranking, killed record, source ledger,
  bibliography, decision log, and project state.

Each candidate first receives a fatal-gate verdict. Only candidates without a
fatal failure are scored on the preregistered Phase 3A dimensions. Subjective
importance cannot compensate for a false theorem, a subsuming prior result, or
an unnatural assumption. `PROJECT_STATE.md` is the last file modified.

## 9. Verification

Completion requires read-only checks that:

- the frozen digests recompute exactly;
- every input idea has exactly one allowed terminal status;
- every killed idea appears in `KILLED_IDEAS.md` with the failed gate and reverse
  evidence, if any;
- only gate-eligible ideas appear in the score table and finalist list;
- the finalist count is between zero and three;
- all audit files distinguish proof, certificate, heuristic, and search
  non-result;
- no file claims Phase 3B work, a complete proof, an experiment, or paper
  drafting;
- `PROJECT_STATE.md` has the latest modification time among required mutable
  state files.
