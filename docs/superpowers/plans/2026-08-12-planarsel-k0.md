# PLANARSEL-K0 Execution Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans
> to implement this plan task-by-task. No subagent delegation is authorized in
> this workspace.

**Goal:** Execute the frozen PLANARSEL-K0 theorem kernel to exactly one legal
Terminal A--E without claiming more than the proof and collision evidence.

**Architecture:** Separate source reconstruction, boundary mathematics,
construction lower bounds, extremal/upper route, finite falsification,
collision audit, and terminal governance into focused evidence files.  Run the
finite search only after its specification and tests exist.  Update references,
then the decision log, then `PROJECT_STATE.md` last.

**Tech Stack:** Markdown proof records, primary PDF full texts, Python standard
library plus SymPy/SciPy where available, exact rational arithmetic, interval
or algebraic certificates when possible, SHA-256 read-only acceptance checks.

## Global Constraints

- Frozen protocol SHA-256:
  `B4C9C538FE4E88F2FF500A6E152E9D03E69924B341C529E7132C5B625F19C28A`.
- Unique route: `H1 — EXTREMAL-MEASURE REDUCTION PLUS PLANAR GEOMETRY`.
- Falsifier: only `n=3`, support sizes `m=2..6`, CPU-scale.
- At most 15 additional primary full texts; non-hits have zero novelty value.
- No paper, abstract, Introduction, PLANARSEL-K1, automatic Idea, or new topic.
- `PROJECT_STATE.md` must be the final write.

---

### Task 1: Reconstruct the two governing sources

**Files:**
- Create: `literature/planarsel_k0/SOURCE_LEDGER.md`
- Create: `theory/planarsel_k0/SOURCE_FORMALIZATION.md`

**Interfaces:**
- Consumes: official PDFs and frozen definitions.
- Produces: exact theorem statements, proof dependencies, known cells and
  open-question quantifiers used by all later tasks.

- [ ] Download both official primary PDFs and record SHA-256.
- [ ] Extract complete text and render theorem/proof pages for visual review.
- [ ] Read definitions, all cited bounds, appendices, and proofs.
- [ ] Re-derive the squared-loss decomposition and `F=1+sup R` identity.
- [ ] Record discrepancies between distribution, dataset, sequence, and
  repetition formulations.

### Task 2: Prove normalization and boundary facts

**Files:**
- Create: `theory/planarsel_k0/NORMALIZATION_AND_BOUNDARY_AUDIT.md`
- Create: `theory/planarsel_k0/ASSUMPTION_LEDGER.md`

**Interfaces:**
- Consumes: Task 1 quantifiers.
- Produces: admissible normalizations and compactness/nonattainment warnings.

- [ ] Prove translation, nonzero scaling, and orthogonal invariance.
- [ ] Prove finite multiset/distribution correspondence and its rational-mass
  limitation.
- [ ] Audit irrational approximation under fixed support and explain support
  discontinuity at zero mass.
- [ ] Analyze `V=0`, rare atoms, escaping atoms, and nonattained suprema.
- [ ] State exactly which normalizations preserve the admissible class.

### Task 3: Analyze frozen lower-bound families

**Files:**
- Create: `theory/planarsel_k0/LOWER_BOUND_CONSTRUCTIONS.md`

**Interfaces:**
- Consumes: Task 2 invariances.
- Produces: exact formulas/certificates and conjecture inputs for H1/falsifier.

- [ ] Enumerate L1 count classes and optimize its exact one-parameter formula.
- [ ] Enumerate L2 triangle count triples and derive exact subfamily formulas.
- [ ] Enumerate L3 parallelogram-support count vectors without imposing
  central mass symmetry.
- [ ] Give exact rational/algebraic certificates for every claimed witness.
- [ ] Record whether each mechanism extends naturally to general `n`.

### Task 4: Push H1 to its first unavoidable obligation

**Files:**
- Create: `theory/planarsel_k0/EXTREMAL_REDUCTION.md`
- Create: `theory/planarsel_k0/UPPER_BOUND_ATTEMPT.md`

**Interfaces:**
- Consumes: Tasks 1--3.
- Produces: a globally valid structural/upper theorem or an exact failure
  point with counterexample risks.

- [ ] Express the numerator as distance to the equal-weight Minkowski average.
- [ ] Test moment-extreme, Voronoi, support-hyperplane, and dual/minimax
  reductions against support discontinuity.
- [ ] Audit Caratheodory/Maurey substitutions field by field.
- [ ] Prove any support-size reduction before using finite geometry.
- [ ] If no reduction survives, isolate the first false/unproved implication
  and retain only rigorously valid partial bounds.

### Task 5: Build and run the frozen falsifier

**Files:**
- Create: `validation/planarsel_k0/SEARCH_SPEC.md`
- Create: `validation/planarsel_k0/check_planarsel.py`
- Create: `validation/planarsel_k0/TEST_LEDGER.md`

**Interfaces:**
- Consumes: candidate statements from Tasks 3--4.
- Produces: exact witnesses, counterexamples, or heuristic diagnostics only.

- [ ] Specify canonical coordinates, count-vector enumeration, objective,
  evidence labels, resource cap, and non-hit semantics.
- [ ] Write tests for known feasible/degenerate cases, invariances, exact
  rational numerator, and float-to-rational re-evaluation.
- [ ] Run the tests before the search and stop on failure.
- [ ] Search `m=2..6` under the frozen family boundary.
- [ ] Re-evaluate the strongest outputs exactly or label them `HEURISTIC`.

### Task 6: Perform theorem-lineage collision audit

**Files:**
- Modify: `literature/planarsel_k0/SOURCE_LEDGER.md`
- Create: `literature/planarsel_k0/COLLISION_MATRIX.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: exact candidate statements from Tasks 3--5.
- Produces: field-level novelty/standardness verdict.

- [ ] Retrieve and read at most 15 additional primary full texts across every
  frozen lineage.
- [ ] Search 2025-08-12 through 2026-08-12 citations and follow-ups.
- [ ] Compare input, selectable support, weights, repetitions, moments,
  dimension, quantifiers, and conclusion.
- [ ] Verify bibliographic fields from official pages/DOIs/arXiv.
- [ ] Trigger Terminal D if simple reparameterization supplies the theorem.

### Task 7: Proof audit, red team, and terminal

**Files:**
- Create: `theory/planarsel_k0/PROOF_AUDIT.md`
- Create: `theory/planarsel_k0/RESULT.md`
- Create: `review/PLANARSEL_K0_RED_TEAM.md`
- Create: `strategy/planarsel_k0/FINAL_DECISION.md`

**Interfaces:**
- Consumes: all prior evidence.
- Produces: exactly one Terminal A--E with calibrated credit.

- [ ] Audit implications, assumptions, boundary cases, hand cases, search
  cross-checks, second routes, and most-likely failure points.
- [ ] Apply the Terminal A/B structural and ICLR gates literally.
- [ ] Record one terminal and prohibit automatic continuation.

### Task 8: Final governance and read-only acceptance

**Files:**
- Modify: `DECISION_LOG.md`
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: final hashes and test outputs.
- Produces: immutable project terminal/state record.

- [ ] Hash all core files and audit bibliography uniqueness/braces.
- [ ] Append terminal evidence to `DECISION_LOG.md`.
- [ ] Update `PROJECT_STATE.md` last with progress and all active counts.
- [ ] Perform only read-only checks afterward: fresh tests, required files,
  frozen/history hashes, citations, single terminal, and write order.
