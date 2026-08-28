# Phase 1R8 Architecture Candidates

**Scope:** design comparison only.  No architecture below is authorized for
execution, and no example is a scientific Object Card.

## Common non-negotiables

Every candidate must preserve S3-P2, the frozen historical record, the legal
zero-survivor outcome, the future discovery order

`source-supported native ML problem -> one exact research uncertainty -> probe-eligibility candidate`,

and separate PI approval before any probe.  A design that requires paper story,
target theorem or probe construction to identify a native problem is invalid.

## A — Single-pass broad intake

### Flow

One analyst reads sources and, in one record, identifies the ML problem,
formalizes the object, states an uncertainty and judges probe eligibility.

### Advantages

- low clerical burden and fast throughput;
- easy to cover many domains under a short cap;
- fewer handoff artifacts.

### Structural risks

- downstream theorem taste can silently determine upstream problem identity;
- object, uncertainty and probe can co-adapt, defeating theorem-drift audits;
- historical renaming is hard to localize because all judgments share one
  mutable record;
- early fatal-gate evidence and speculative scientific value are easily mixed;
- a single analyst can protect a preferred survivor by rewriting its parent.

### Minimum control that would be needed

Timestamped field locks inside the record and an independent audit.  Those
controls recreate most of a multi-pass architecture while retaining a less
auditable data model.

## B — Two-pass independent intake

### Flow

Pass 1 constructs source-native Object Cards without paper or probe fields.
After those cards are frozen, Pass 2 independently extracts one exact research
uncertainty and assesses possible probe eligibility.

### Advantages

- directly blocks paper-first object construction;
- preserves unknown proof structures longer than program-first generation;
- exposes whether the uncertainty is genuinely inherited from a native object;
- makes zero valid objects and zero uncertainties natural outcomes.

### Structural risks

- “independence” can remain procedural prose unless records and hashes are
  physically separated;
- source sampling may already be biased by anticipated theorem stories;
- a later pass may still edit or replace a parent card;
- eligibility can drift into a full probe protocol unless the boundary is
  explicit.

### Minimum control that would be needed

Separate artifacts, parent hashes, pass-specific forbidden fields, append-only
repairs and a no-replacement rule.

## C — Explicit-open-problem mining

### Flow

Search recent papers, workshops and surveys for author-stated open questions;
translate each into a native object and seek a bounded uncertainty.

### Advantages

- strong source traceability;
- high probability that the community recognizes the stated problem;
- cheap initial sampling and easy auditing of the source locus.

### Structural risks

- authors' open-problem wording is often paper-relative rather than learner-
  native;
- explicit status can be mistaken for importance, novelty or tractability;
- heavily advertised questions are collision-prone;
- source wording can conceal hidden access, an unknown optimum or a full
  theorem rather than an independently testable uncertainty;
- mining only explicit questions reduces breadth and can Goodhart on prose.

### Minimum control that would be needed

Explicit-open status must receive zero credit, implicit tensions must remain
eligible, and the same native-object and collision gates must apply.  With
those controls C becomes a source stratum, not a complete architecture.

## D — Barriered two-pass independent intake

### Flow

1. Freeze a complete historical exclusion manifest.
2. Pre-register a bounded, source-level sampling frame; record sources and
   exact evidence loci without creating scientific objects.
3. Build Object Cards in separate files with theorem/story/probe fields
   forbidden; close failures and hash-freeze valid parents.
4. Create exactly one Uncertainty Card for each selected frozen parent,
   inheriting the parent hash and prohibiting parent edits.
5. Complete eligibility-only audits; choose one of the three S3-P2 probe types
   or `NO LEGAL PROBE TYPE`, without designing a protocol.
6. Propose at most three unranked candidates versus the null option for PI
   review.

### Advantages

- retains B's object-first independence;
- makes cross-pass theorem drift mechanically visible;
- separates source evidence from scientific synthesis, so source sampling
  cannot itself award object credit;
- localizes first-failure gates and supports deterministic stop rules;
- protects unknown proof structure while keeping every later investment
  bounded;
- creates a clean audit trail without requiring a full S1 novelty audit before
  signal.

### Structural risks

- more clerical artifacts than B;
- hashes do not guarantee intellectual independence;
- analysts may anticipate downstream criteria while sampling sources;
- excessive formality can starve breadth.

### Required controls

- pre-registered domain/query budgets with no survival quota;
- source-locus acceptance tests;
- separate authorship passes where practical, otherwise a blinded re-read
  discipline recorded in the audit;
- only clerical, append-only repair after freeze; material change closes the
  record;
- null option and zero-candidate outcome remain explicit.

## Candidate status

These are design alternatives, not a scientific portfolio.  Their selection is
made only in `ARCHITECTURE_COMPARISON.md` under the frozen lexicographic rule.
