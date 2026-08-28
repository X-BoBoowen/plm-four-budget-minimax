# G07 Phase 3A Round 1 Protocol

## Freeze Header

- Round: Phase 3A — Idea Tournament, Knockout and Decisive Falsification
- Inputs: G07-I01, G07-I02, G07-I03, G07-I04, G07-I06
- Method: **analysis-led, exact enumeration on demand**
- Allowed terminal statuses:
  - `KILL`
  - `DEMOTE / PARK`
  - `ADVANCE TO FINAL TOURNAMENT`
- Finalist cap: 3; zero is allowed.
- Freeze rule: this protocol becomes immutable when its SHA-256 is logged in
  `DECISION_LOG.md` as `FROZEN BEFORE OBSERVATION`.
- Observation boundary: no Phase 3A probe result, new literature search, or
  enumerator implementation may precede that log entry.

## 1. Frozen Baseline and Identity Rule

All candidate theorems retain the Phase 2 frozen baseline:

1. finite-horizon MDP;
2. known bounded stagewise linear features;
3. exact linear reward realizability;
4. anchor unsquared uniform inherent Bellman error over the full backup-parameter
   set;
5. adaptive offline tuples under anchor Assumption 2.3;
6. feature-mean comparator coverage `C_{D,pi}`;
7. one unknown globally optimal covered comparator for the exact fork;
8. no policy completeness, all-action coverage, generative access, known optimal
   policy, exact `Q*` realizability, or stronger model assumption.

An idea is judged only under its frozen Phase 2 theorem identity. Any material
change to its conclusion, exponent, controlling parameter, quantifiers, or
assumptions requires a new ID and cannot advance in this round. In particular,
G07-I06 is the geometric-mean theorem, not a generic approximately-optimality
project.

## 2. Evidence and Exactness Rules

Every positive or negative conclusion must be labelled as exactly one of:

- **EXACT SYMBOLIC RESULT:** algebraic identity/inequality or exhaustive checking
  of a finite set whose sufficiency has been proved.
- **CERTIFIED RATIONAL BOUND:** a rational, reproducible one-sided certificate;
  it need not solve the underlying continuous optimum exactly.
- **FLOATING-POINT ESTIMATE:** tolerance-dependent heuristic evidence only.
- **SEARCH NON-RESULT:** no witness in the stated search class; never evidence
  that the unsearched theorem is true.

Additional rules:

1. Rational inputs do not make continuous optimization exact.
2. A finite check is exact only after proving reduction to finitely many
   deterministic policies, polytope vertices/faces, or piecewise-linear cells.
3. A grid is never exact.
4. Failure to find a violation never certifies a constraint.
5. Solver failure, timeout, or numerical instability is a tool failure, not
   mathematical infeasibility.
6. A computational witness must expose all residuals required by the relevant
   probe, not a single aggregate feasibility flag.

## 3. Amendment Rule

Frozen content is not overwritten. A necessary correction is appended under an
`AMENDMENT` heading in this file and in `DECISION_LOG.md`, with the correction,
reason, ISO-8601 time with timezone, whether a Phase 3A probe or new search result
had already been observed, and a new SHA-256. An amendment cannot retroactively
weaken a gate or rescue an idea that met a frozen fatal condition.

## 4. Gate Ordering Shared by All Ideas

For each idea, apply gates in this order:

1. theorem coherence and frozen-baseline consistency;
2. decisive counterexample or logical obstruction;
3. material prior-work collision;
4. assumption realism, observability, and computational integrity;
5. existence of a concrete technical route and first proof obligation;
6. ICLR minimum bar and anchor independence;
7. scoring, only if no fatal gate fired.

A high score cannot override Gates 1–6. Status meanings are:

- `KILL`: a frozen fatal condition is established at exact-symbolic,
  certified-rational, or theorem-level primary-source strength.
- `DEMOTE / PARK`: the theorem is not refuted, but the decisive route, evidence,
  collision safety, or minimum-bar case is too weak for this round. Floating
  evidence and search non-results can support this status but cannot by
  themselves cause `KILL`.
- `ADVANCE TO FINAL TOURNAMENT`: no fatal gate fired and every common advancement
  criterion in Section 10 is met.

## 5. G07-I01 — Exact-Setting Linear Upper

### Theorem identity

Under the frozen exact baseline with one unknown globally optimal comparator
whose feature mean is covered, obtain a polynomial-time offline learner with a
leading misspecification term linear in `epsilon_BE`, up to stated statistical
terms, without strengthening access, coverage, completeness, or realizability.

### Decisive falsification target

An exact-baseline indistinguishable family with a covered globally optimal
policy for which every common learner output incurs
`Omega(sqrt(epsilon_BE))` regret while dimension, horizon, and action count are
independent of `epsilon_BE`.

### Cheapest valid probe

The shared I01/I02 finite-family audit at H=2 or H=3, low dimension, using:

1. paired latent states with opposite optimal feature directions;
2. cancellation across initial context/mixture branches;
3. stagewise cancellation with covered unconditional mean and hidden
   conditional action signs.

### What the probe can prove

- A fully independently certified indistinguishable family can refute the
  candidate upper statement.
- A repeated exact obstruction shared by all three families can expose a
  one-sided optimality lemma worth proving.
- A finite structural obstruction can rule out the audited gadget class.

### What the probe cannot prove

- No witness in the three families does not prove the upper theorem.
- A grid, floating solver, or bounded parameter box does not cover continuous,
  high-dimensional, or different-state constructions without a finite-reduction
  proof.
- Optimality of one enumerated policy does not establish uniform IBE.

### `KILL`

Apply `KILL` if either:

1. a witness has independent exact-symbolic or certified-rational certificates
   for every constraint in Section 9, its asymptotic square-root scaling is
   algebraically established, and the resulting statement logically contradicts
   I01; or
2. a primary theorem already subsumes I01 under equal or weaker assumptions with
   equal or stronger efficiency and rate, leaving no material G07 contribution.

A witness that satisfies all finite-instance constraints but whose asymptotic or
uniform-parameter proof still needs audit is labelled
`COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT`; it blocks advancement but causes
`DEMOTE / PARK`, not automatic `KILL`.

### `DEMOTE / PARK`

Apply `DEMOTE / PARK` if no certified counterexample refutes I01, but at least one
of the following holds:

- all three finite probes are search non-results without a common exact
  optimality obstruction;
- only a nonconstructive slogan, unobservable certificate, or stronger coverage
  assumption supports the linear step;
- the first proof obligation remains undefined;
- the best credible result is an anchor-specific patch below the ICLR bar;
- a counterexample candidate still requires proof audit.

### `ADVANCE TO FINAL TOURNAMENT`

Apply `ADVANCE TO FINAL TOURNAMENT` only if:

1. no exact/certified counterexample or subsuming theorem is found;
2. all three families fail for explicitly recorded constraints, with at least two
   failures tied to a common exact optimality mechanism rather than search scope;
3. that mechanism yields a concrete candidate one-sided optimality object and a
   first proof obligation that could replace the anchor `epsilon_BE/sigma` loss;
4. the route respects the frozen baseline and polynomial-time requirement;
5. all common advancement criteria in Section 10 hold.

### Reverse evidence if I01 fails

A certified square-root family is strong evidence for I02. A near-witness that
fails only global optimality identifies the precise exact-setting barrier but is
not evidence that I02 is true.

## 6. G07-I02 — Exact-Setting Square-Root Lower

### Theorem identity

Under the same frozen exact baseline, construct a constant-horizon,
constant-dimensional, constant-action indistinguishable family with a covered
globally optimal comparator and `Omega(sqrt(epsilon_BE))` regret.

### Decisive falsification target

The target is failure of every mean-cancellation mechanism because global
optimality plus feature-mean coverage forces observability/identifiability in a
way incompatible with the required value separation, or because uniform IBE
cannot stay at `epsilon_BE` under square-root separation.

### Cheapest valid probe

The same three finite-family attempts as I01, with primary attention to making
the Phase 2 lower comparator globally optimal without adding coverage or access.

### What the probe can prove

- A fully certified family can establish a concrete lower-bound candidate and
  simultaneously attack I01.
- Exact algebra can prove that a named cancellation mechanism cannot satisfy all
  constraints.

### What the probe cannot prove

- Failure of three families does not prove that no lower bound exists.
- A finite instance without an algebraic `epsilon_BE -> 0` family does not prove
  square-root scaling.
- An optimal comparator outside the covariance range does not satisfy the frozen
  coverage assumption.

### `KILL`

Apply `KILL` only if either:

1. an exact general lemma, valid under the frozen baseline, proves that the
   observational-equivalence and value-separation requirements needed by I02 are
   incompatible with covered global optimality; or
2. a primary lower theorem already contains the same exact-setting result and
   construction under equal or weaker assumptions, leaving no material novelty.

Three failed gadget classes alone cannot trigger `KILL`.

### `DEMOTE / PARK`

Apply `DEMOTE / PARK` if:

- all three mechanisms have a recorded first broken constraint and no fourth
  structurally distinct mechanism or general repair is identified;
- only floating or grid evidence supports feasibility;
- a candidate satisfies finite constraints but lacks certified uniform IBE,
  asymptotic scaling, or constant-complexity verification;
- the only repair reintroduces a nonoptimal comparator or strengthens the frozen
  baseline;
- collision or ICLR-minimum-bar evidence is unresolved.

### `ADVANCE TO FINAL TOURNAMENT`

Apply `ADVANCE TO FINAL TOURNAMENT` only if:

1. at least one family is labelled
   `COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT` after independent certificates
   for optimality, coverage, IBE, observation, value separation, and complexity;
2. the `sqrt(epsilon_BE)` scaling mechanism is explicit and not hidden in growing
   dimension, horizon, or action count;
3. the first remaining proof audit is precise and bounded;
4. no fatal collision or baseline violation exists;
5. all common advancement criteria in Section 10 hold.

### Reverse evidence if I02 fails

A common exact obstruction linking covered optimality to identifiability is
positive evidence for I01. Independent gadget failures without a common lemma
only lower I02's feasibility estimate.

## 7. G07-I03 — Margin Exponent Characterization

### Theorem identity

Under a natural optimal-occupancy margin/tail condition compatible with the
frozen mean-coverage setting, derive a genuinely IBE-specific rate curve with
misspecification exponent `(alpha+1)/(alpha+2)` and a credible matching lower
program, not merely a classification fast rate applied stagewise.

### Decisive falsification target

Show that the exponent is only the scalar optimization of
`epsilon/sigma + K sigma^(alpha+1)`, that the needed localization is unavailable
before the anchor proof's mean-coverage bottleneck, or that an equal/weaker prior
theorem already supplies the claimed contribution.

### Cheapest valid probe

Theorem-level comparison with Hu–Kallus–Uehara, Chen–Jiang, Wang–Cui–Du,
Liu–Snyder–Wei and closest forward/backward margin neighbors, combined with an
exact calculus derivation, H=1 reduction, observability check, uniform-gap
endpoint check, and minimal matching-lower feasibility audit. No code is
authorized merely to preserve portfolio balance.

### What the probe can prove

- A theorem-level subsumption or a logical inability to perform localization
  under frozen mean coverage can kill the candidate.
- Exact exponent derivation can show that the exponent itself is not the new
  structural content.

### What the probe cannot prove

- A search non-result does not establish novelty.
- An H=1 analogy alone does not refute a sequential theorem.
- A known upper rate does not by itself rule out a new matching lower or
  IBE-specific mechanism.

### `KILL`

Stop at the first established fatal condition:

1. a prior theorem directly contains the new exponent under equal or weaker
   assumptions;
2. only a known margin upper bound remains;
3. the sequential contribution is only stagewise addition of classification
   fast rates;
4. frozen mean coverage is insufficient to perform the required localization;
5. no reasonable matching-lower program remains after the minimal family audit;
6. the margin can act only through stronger state-action coverage;
7. the unknown optimal-occupancy condition requires an unavailable oracle or an
   unestimable quantity as algorithm input.

### `DEMOTE / PARK`

Apply `DEMOTE / PARK` if no fatal condition is established but collision safety,
the sequential mechanism, the matching lower, or the observability of the
condition remains materially unresolved after the specified audit.

### `ADVANCE TO FINAL TOURNAMENT`

Apply `ADVANCE TO FINAL TOURNAMENT` only if the surviving claim is simultaneously
IBE-specific, valid under mean coverage without an occupancy oracle, materially
different from H=1 and uniform-gap prior results, paired with a credible matching
exponent program, and satisfies Section 10.

### Reverse evidence if I03 fails

Failure at localization shows that margin fast rates require a richer local
coverage/identifiability object; that information may sharpen I04's necessity
audit but does not rescue I04.

## 8. G07-I04 — Occupancy Transversality Characterization

### Theorem identity

Use the Phase 2 `kappa_*(r)` occupancy/data-span geometry as a natural,
noncircular parameter that characterizes when exact-baseline misspecification
admits linear rather than square-root robustness, without assuming a free
occupancy oracle or ignoring covariance scale.

### Decisive falsification target

Exhibit a fatal non-equivalence: fixed `kappa_*(r)` with arbitrarily poor
covariance scale; positive `kappa` with square-root hardness; zero `kappa` with a
linear-easy problem; equivalence to standard coverage/condition number; or an
upper theorem that requires the unknown full occupancy body as oracle input.

### Cheapest valid probe

Compute or bound `kappa_*(r)` in five explicit finite MDP classes:

1. full local coverage;
2. anchor-lower-like geometry;
3. mean-cancelled geometry;
4. flat optimal face with harmless ties;
5. positive transversality with incomplete or rescaled covariance.

Then compare bidirectionally with mean coverage, feature covariance, density
ratio concentrability, metric regularity/local identifiability, and Neu–Okolo
occupancy quantities.

### What the probe can prove

- Exact finite geometry can refute necessity or span-only sufficiency.
- Covariance rescaling at fixed span can prove that a span-only parameter omits
  statistical scale.
- Theorem-level comparison can establish a rename/collision.

### What the probe cannot prove

- Projection angles alone cannot establish a statistical characterization.
- A computed value for one radius does not establish the `r -> 0` limit.
- A nonlinear ratio over a continuous occupancy polytope is not exact merely
  because all vertices are rational.

### `KILL`

Stop at the first established fatal condition:

1. `kappa` is standard coverage or a condition number under a change of notation;
2. it cannot account for covariance scale;
3. positive `kappa` is insufficient for linear robustness;
4. zero `kappa` is not necessary for hardness;
5. the theorem requires the full occupancy set or an occupancy optimizer as a
   free oracle;
6. only a one-way sufficient condition remains rather than a characterization.

### `DEMOTE / PARK`

Apply `DEMOTE / PARK` if the five classes do not trigger a fatal gate but the
`r -> 0` quantity is only heuristically estimated, its relation to covariance is
not closed, or no oracle-free first proof obligation is available.

### `ADVANCE TO FINAL TOURNAMENT`

Apply `ADVANCE TO FINAL TOURNAMENT` only if `kappa_*(r)` survives all five classes,
is neither a standard coverage rename nor circular in the target error, includes
covariance scale in a natural observable formulation, supports both necessity
and sufficiency routes without a free occupancy oracle, and satisfies Section 10.

### Reverse evidence if I04 fails

A covariance-scale failure identifies what any future geometric parameter must
include. A zero-`kappa` linear-easy example separates harmless optimal-face
degeneracy from genuine hardness.

## 9. G07-I06 — Approximately-Optimal Geometric Interpolation

### Theorem identity

For a comparator with global suboptimality `Delta` and frozen mean coverage,
derive a nontrivial misspecification term
`sqrt(epsilon_BE (epsilon_BE + Delta))`, including the linear endpoint at
`Delta=0`, without reducing to the anchor bound plus `Delta` or to the
performance-difference lemma.

### Decisive falsification target

Find a structural or certified family with arbitrarily small `Delta>0` and
square-root hardness, or prove that scalar global `Delta` does not control the
local advantage ambiguity required by the formula.

### Cheapest valid probe

Attack the formula using exact endpoint algebra, reward scaling, rare-branch
embedding, and mixture constructions. Track how `epsilon_BE`, `Delta`, coverage,
observation, and regret co-scale; then audit quantification over any comparator
with the same `(Delta,C)` and whether the learner knows `Delta`.

### What the probe can prove

- A certified arbitrarily-small-positive-`Delta` square-root family kills the
  geometric-mean theorem.
- A quantifier contradiction or absence of local control can kill the theorem if
  algebraically established under the frozen baseline.
- Endpoint analysis can show dependency on I01/I02.

### What the probe cannot prove

- Endpoint agreement does not derive an interpolation.
- A failed rare-branch attempt does not prove continuity.
- A different discontinuity or threshold theorem does not rescue I06.

### `KILL`

Stop at the first established fatal condition:

1. arbitrarily small positive `Delta` permits a square-root-hard family;
2. the only valid upper is the anchor bound plus `Delta` or a direct
   performance-difference corollary;
3. the geometric mean is only dimensional/endpoint interpolation with no
   structural inequality controlling local ambiguity;
4. no credible matching-lower mechanism exists after the three stress tests;
5. global scalar `Delta` does not control local advantage ambiguity;
6. I02's exact-setting lower candidate is independently certified strongly
   enough to contradict the `Delta=0` endpoint.

### `DEMOTE / PARK`

Apply `DEMOTE / PARK` if the formula is not refuted but no structural derivation,
matching-lower route, or coherent observable quantification survives. This
status cannot be used to replace the formula with a threshold or discontinuity.

### `ADVANCE TO FINAL TOURNAMENT`

Apply `ADVANCE TO FINAL TOURNAMENT` only if the exact geometric-mean formula
survives every stress test, has a concrete local-ambiguity inequality not
equivalent to `existing bound + Delta`, remains coherent whether or not the
learner knows `Delta`, has a plausible matching lower, is consistent with the
exact fork, and satisfies Section 10.

### Reverse evidence if I06 fails

A failure may support a future threshold/discontinuity idea. That idea must
receive a new ID and pass generation, consistency, collision, and distinctness
gates; it cannot replace I06 or advance in Phase 3A.

## 10. Shared Exact-Fork Constraint Specification

Every I01/I02 attempted family must report independently:

1. **Bounded-reward residual:** maximum violation of the stated reward bound.
2. **Transition residual:** maximum row-sum, nonnegativity, and support violation.
3. **Anchor-data residual:** violation of adaptive-tuple measurability and data
   support conditions.
4. **Optimality residual:** maximum positive value advantage over the claimed
   globally optimal policy across candidate MDPs.
5. **Coverage residual:** range-membership residual for the optimal feature mean
   and excess of `C_{D,pi*}` over the stated constant, using the declared
   Moore–Penrose pseudoinverse convention.
6. **IBE residual:** supremum over the complete backup-parameter set of Bellman
   projection error minus the declared `epsilon_BE`; any finite reduction must be
   proved.
7. **Observational-distance residual:** exact total-variation or parameter
   discrepancy on the entire infinite-sample offline observation law.
8. **Value-separation residual:** target gap minus the smallest worst-MDP regret
   of any common output policy; the policy minimization must be exact or
   one-sided certified.
9. **Complexity scaling:** explicit `d`, `H`, `|A|`, and proof that none depends on
   `epsilon_BE`.

Only a family with independent certificates for all nine items may be labelled
`COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT`. The label is not a theorem
announcement.

## 11. Common Advancement Criteria and Scoring

Every `ADVANCE TO FINAL TOURNAMENT` candidate must satisfy all of:

1. theorem not broken by counterexample or logic;
2. no material prior-work collision;
3. natural assumptions;
4. at least one concrete technical route;
5. non-negligible probability of the minimum ICLR bar;
6. successful result is not an anchor-specific patch;
7. first proof obligation is explicit;
8. failure remains informative or research cost is reasonable.

Only fatal-gate survivors receive 1–10 scores with uncertainty intervals for:

- ICLR relevance;
- conditional significance if true;
- novelty/collision safety;
- theorem sharpness;
- assumption realism;
- structural reusability;
- proof feasibility;
- cheapest decisive-test quality;
- bidirectional research value;
- computational/observability integrity;
- anchor independence;
- risk that only a weaker sub-ICLR result is provable, where 10 means high risk.

Each scored survivor also receives qualitative entries for conditional paper
value, estimated probability of reaching the minimum ICLR bar, expected research
value, dominance, most likely fatal failure, and decision-reversing evidence.
Scores are not averaged mechanically. Fatal gates precede expected research
value. I01 is not favored for being an upper bound and I02 is not favored for
being easier to attempt.

## 12. Targeted Collision and Reviewer Audit

For each idea, inspect only literature material to its claimed new structure and
record:

- closest theorem;
- exact assumption/conclusion difference;
- whether the difference is material;
- strongest likely Reviewer 2 anchor-specific objection;
- structural explanation required for ICLR;
- remaining distance to the minimum ICLR bar.

New searches begin only after freeze and use primary sources. Search queries and
negative results enter `literature/SOURCE_LEDGER.md`; verified new sources enter
`literature/references.bib` only after field-level verification.

## 13. Programming Authorization Gate

No program is required by default. Code is authorized only if an analytic probe
leaves a preregistered gate undecided and the target admits a proved finite
reduction. Before implementation, tests must exist for:

1. a known feasible instance;
2. a known infeasible or violating instance;
3. rational-versus-float consistency;
4. the complete residual-output schema.

Tests must first fail for the intended missing implementation. The minimal
implementation may then be written and all tests rerun. Randomized components,
if any, use a recorded fixed seed. Outputs retain their evidence-tier labels.

## 14. Round Boundary

Phase 3A ends after terminal statuses, eligible-only scores, at most three
finalists, decisive remaining unknowns, synchronized records, and a final
`PROJECT_STATE.md` update. It does not select a champion, start a complete proof,
run experiments, draft a paper, or enter Phase 3B.

