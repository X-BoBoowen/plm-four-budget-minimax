# Execution-ready design for the selected R1 architecture

## Status and phase boundary

Proposed future phase:

`R5-R1-EXEC — ONE-ROUND EXPLICIT OPEN-PROBLEM THEOREM BOUNTY`

Current status: `DESIGNED — NOT AUTHORIZED — NO DOMAIN, SOURCE, OBJECT OR
PROBE EXISTS`.

The phase is one source-to-probe allocation round, not another governance
design.  It either returns null or a portfolio of at most three eligible
candidates.  Under a separately explicit conditional clause in the execution
authorization, it may run at most one frozen mathematical probe.  It cannot
create a second phase, refill a source/formulation slot, or switch to R2/R3.

## 1. One-decision authorization architecture

The next PI decision, if favorable, must be one explicit instrument containing
both of these independent clauses:

1. authorize the frozen R1 source intake, parent/formulation generation,
   fatal/collision screens and portfolio construction; and
2. **optionally and explicitly** authorize at most one conditionally selected
   probe under the frozen selector and resource cap below.

Eligibility alone never authorizes a probe.  Clause 2 is the authorization;
without it the phase stops at the portfolio.  With it, the selector may
identify one probe only after the complete batch is sealed and audited.  This
is a result-blind conditional allocation, not a survivor-created right.  Thus
the maximum number of additional PI decisions before a first mathematical
probe is `1`; the expected number is `1`.  Zero candidates or a selector tie
executes zero probes.

## 2. Source intake frame

### Domain and time frame

- Exactly `3` nonoverlapping native ML-theory domain strata are named by the PI
  in the single execution authorization.  This design selects none.
- Publication window: `2024-01-01` through `2026-08-13`, inclusive.
- Core venues: ICLR, ICML, NeurIPS and COLT.  An official proceedings,
  OpenReview or author arXiv full text is primary; blogs, surveys, talks and
  model-generated summaries are not source leads.
- Execution time cap: `15` working days, including any conditionally
  authorized probe.

### Exact query architecture

For each domain stratum, execute exactly twelve query endpoints: each of the
four venues crossed with the three frozen semantic families below.  Domain
tokens are the PI-named stratum label plus its at-most-six frozen synonyms.

1. **Explicit-question family**

   ```text
   (<domain tokens>) AND
   ("open problem" OR "remains open" OR "we leave open" OR
    "future work" OR "we conjecture" OR "unknown whether") AND
   (theorem OR bound OR rate OR lower-bound OR characterization)
   ```

2. **Assumption-boundary family**

   ```text
   (<domain tokens>) AND
   ("remove the assumption" OR "without assuming" OR "necessity" OR
    "is it possible" OR "whether one can") AND
   (theorem OR proposition OR corollary OR guarantee)
   ```

3. **Tightness/transition family**

   ```text
   (<domain tokens>) AND
   (tight OR optimal OR sharp OR gap OR transition OR threshold) AND
   (open OR unknown OR conjecture OR question)
   ```

The query endpoint budget is exactly `36`.  Query variants, spelling fixes and
API retries consume the same endpoint; they do not create refill rights.

### Primary full-text budget

- Discovery budget: at most `18` successfully read independent primary full
  texts, at most six per domain stratum.
- Theorem-lineage/collision reserve: at most `12` additional independent
  primary full texts, four per shortlisted parent.
- Total successful primary full-text cap: `30`.  A failed retrieval consumes
  a query/retrieval attempt but not a successful-read slot; no extra query
  endpoints are created.
- Every admitted source must be read in full, including theorem statements,
  assumptions, proof dependencies, appendices and the exact open-question
  paragraph.  Abstract-only evidence cannot create a parent.

### Forward/backward citation requirement

For each of at most three shortlisted parents, the four-text reserve is
assigned before retrieval:

1. closest backward theorem ancestor named by the source;
2. most recent available forward-citing primary result;
3. closest same-interface formulation-synonym result; and
4. closest adjacent-community theorem capable of a standard reduction.

Additionally run exact-title, exact-open-sentence and two normalized theorem-
statement searches within the 36 endpoint budget.  If a current same-interface
resolution appears, retrieve its full text from the reserve and kill the
parent.  A non-hit is not novelty evidence.  Incomplete forward coverage is
recorded and lowers allocation confidence; it cannot be described as novelty
clearance.

## 3. Source leads and parent problems

### Lead cap

At most `6` source-exact leads may be recorded, no more than two per domain.
Six is a ceiling, not a target.  A lead requires a verbatim open-question quote
with page/section, source hash or stable locator, and the theorem it extends.
No paraphrase-only lead is legal.

### Parent packet

Each lead is screened in one consolidated ledger.  A parent exists only if all
fields below are complete:

1. source-exact open question and locus;
2. native ML object and why it matters;
3. learner/model input and access;
4. explicitly unavailable information;
5. exact model/data/algorithm quantifiers;
6. source theorem and conclusion;
7. one assumption/tightness/transition boundary;
8. closest-theorem lineage and current-resolution result;
9. representative finite or parametric microcosm;
10. proof that deciding the microcosm changes the central bridge, or an
    explicit finite-reduction obligation still owed;
11. one primary route and one adversarial falsifier;
12. dependency graph after the central bridge;
13. positive and negative outcome envelopes;
14. source-native ML decision consequence;
15. R1-PF contribution stack and ICLR floor;
16. strongest standard-reduction objection;
17. exact kill conditions; and
18. evidence confidence without novelty language.

### Parent fatal screen and shortlist

Kill on the first of: no author-explicit question; nonnative target; changed
access; hidden oracle; literal quantifier conflict; direct resolution;
standard corollary; no representative bounded obligation; two independent
nonstandard bridges; every outcome below R1-PF; or required large-GPU
definition/validation.

Shortlist at most three passing parents.  If more than three pass, apply this
result-blind lexicographic order:

1. exact source question and same-interface translation has no caveat;
2. central bridge leaves only source-backed/standard downstream obligations;
3. finite obligation has both positive and negative certificates over the
   same frozen domain;
4. R1-PF has the strongest native decision consequence;
5. collision lineage has the most complete forward/backward coverage;
6. lower planned scientific cost; and
7. stable source identifier in ordinal order.

No numeric average, domain diversity quota, prestige or slot filling is used.
Ties at the third boundary reduce the shortlist rather than invoke a new
criterion.

## 4. Simultaneous formulation generation

### Batch and cap

For every shortlisted parent, generate `K<=3` formulations simultaneously.
All IDs, instructions, exact bytes and a common manifest are frozen and hashed
before any formulation fatal screen or selection.  Zero, one, two or three
formulations are legal; no blank slot may be filled later.

Each pair under one parent must differ materially on all four axes:

1. mathematical object;
2. central mechanism;
3. quantifier arrangement; and
4. ML decision effect.

Synonym changes, constants, dimension instances, stronger assumptions, or
positive/lower restatements of the same bridge are not distinct.  At least one
formulation, if any, must be parametric or necessity-oriented rather than an
isolated exact cell; this controls the PLANARSEL-to-DIMTRANS false-negative
risk without guaranteeing such a formulation survives.

### Formulation fields

Every formulation states: parent inheritance; descriptor; exact theorem
schema marked `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`; native inputs
and unavailable information; all quantifiers; central bridge; finite
representative obligation; positive certificate; negative certificate;
hostile countermodel; dependency graph; source theorem delta; R1-PF outcome;
CPU/symbolic plan; collision synonyms; theorem-drift list; and kill rules.

### Fatal screen, unique child and tombstones

Apply only frozen structural gates: inheritance, type/domain/codomain,
dimension, native access, quantifiers, direct collision, circularity,
standardness, bounded representativeness, one bridge, R1-PF, source-native
falsifier and no theorem drift.

For each parent, at most one child is selected by the frozen lexicographic
order: central decision value; source locality; one-bridge completeness;
finite-certificate scope; adversarial falsifier quality; assumption realism;
quantifier clarity; lower resource cost.  If there is no unique maximum, that
parent selects zero children.

Every nonselected formulation is permanently tombstoned:

`NOT SELECTED — ZERO CREDIT — NO SAME-PARENT REUSE IN R5-R1-EXEC`.

If the selected child later fails, no runner-up, repair, refill, synonym or
same-parent successor may be promoted.  Nonselection is not theorem falsity.

## 5. Probe eligibility

A selected child is probe-eligible only if all twelve conditions pass:

1. no direct or equivalent current theorem collision;
2. native observable input/target and no hidden oracle;
3. exact object, dimensions and quantifiers;
4. a finite certificate or parametric symbolic certificate with an honest
   reduction to the central bridge;
5. exactly one primary mathematical route;
6. exactly one independent adversarial falsifier;
7. positive success would form at least a candidate main theorem, not a local
   sign/cell only;
8. a certified negative outcome gives a named stop, counterexample or access
   boundary;
9. search non-hit, timeout and solver failure are explicitly inconclusive;
10. after the central bridge, no independent representation, algorithmic,
    statistical or systems breakthrough remains;
11. the R1-PF contribution stack remains above the ICLR target; and
12. no large GPU or proprietary model is required.

“Exact” requires a proved finite vertex/cell/policy reduction.  Otherwise the
probe must promise only a certified bound or exact special case.  A grid is
never exact coverage.

## 6. Portfolio and conditional probe selector

- Portfolio cap: `3`; zero is legal and no replacement is generated.
- Each candidate is compared independently with null.  Sunk cost, survivor
  scarcity and domain coverage are inadmissible.
- If conditional probe authority was not included in the PI execution
  decision, stop with the portfolio.
- If it was included, select at most one probe lexicographically by: complete
  central-bridge decision; native consequence; certificate coverage; R1-PF
  strength; collision confidence; then lower cost.  Any incomparability or tie
  yields zero probes.
- Unselected eligible candidates are `ELIGIBLE BUT NOT ALLOCATED — ZERO
  CREDIT`; they gain no automatic future right.

Before observation, the selected probe must freeze one protocol containing the
exact claim, route, falsifier, certificates, tests, resource cap, terminals and
claim prohibitions.  Its SHA-256 and observation state are logged.  Any
material correction terminates the probe rather than amends it.

### Probe resource cap

- one selected object;
- one route, one falsifier, one independent certificate audit;
- at most `3` working days of theory work;
- at most `24` CPU core-hours, `16 GiB` RAM and no GPU;
- one exact/certified family, no replacement family;
- at most four additional source full texts, drawn from unused collision
  reserve only; and
- no automatic proof expansion after a signal.

The result is signal/failure/inconclusive under S3-P2.  A signal receives no
novelty, Idea, Program or paper credit and cannot authorize formalization.

## 7. Governance-cost budget

The future round has at most four governance files:

1. `EXECUTION_PROTOCOL.md` — authority, historical exclusion, domain frame,
   query grammar, budgets and observation freeze in one file;
2. `SOURCE_PARENT_LEDGER.md` — retrieval, source quote, citations, collision
   and parent screen in one file;
3. `FORMULATION_SELECTION_PORTFOLIO.md` — batch manifest, formulations,
   screens, child selection, tombstones, eligibility and null comparison;
4. `FINAL_DECISION.md` — terminal and state.

It has at most ten new scientific/validation files:

- at most three parent/selected-child scientific card bundles;
- one selected probe protocol;
- at most two implementation files;
- at most two test files;
- one immutable raw/certified output; and
- one result plus independent certificate audit.

Primary papers are linked and hashed in the ledger rather than copied into a
new administrative tree.  Existing bibliography/reference files may be
updated but do not become separate phases.  Identity, exclusion, source frame
and execution are covered by the single authorization and first protocol; no
administrative pass receives its own phase.

## 8. Schedule and stop rules

| Working days | Action | Mandatory stop |
|---|---|---|
| 1 | freeze authority, three PI-named strata, query/endpoints and exclusions | mismatch -> null |
| 1--4 | run 36 endpoints; read at most 18 discovery full texts | budget exhausted -> use actual set, no refill |
| 5--6 | source quotes, parent packets, 12-text lineage/collision reserve | first parent fatal gate kills that parent |
| 7 | freeze all K<=3 formulation batches | seal failure -> parent null; no repair |
| 8--9 | fatal screen, unique child and eligibility audit | failed child -> no runner-up |
| 10 | portfolio versus null and conditional selector | empty/tie/no clause 2 -> no probe |
| 11 | freeze one probe protocol and tests, if authorized | any representativeness or protocol defect -> no probe |
| 12--14 | execute one route/falsifier/certificate audit | cap or non-hit -> inconclusive without evidence |
| 15 | terminal, credit/state audit | no extension |

## 9. Future phase terminals

Exactly one of:

1. `R1 ONE PROBE SIGNAL — POST-SIGNAL AUDIT REQUIRES NEW PI AUTHORITY`;
2. `R1 PROBE FAILED — SOURCE LINEAGE CLOSED WITHOUT REPLACEMENT`;
3. `R1 PROBE INCONCLUSIVE — PARK/CLOSE WITHOUT CREDIT`;
4. `R1 ELIGIBLE PORTFOLIO RETURNED — NO PROBE AUTHORITY USED`; or
5. `R1 ZERO ELIGIBLE CANDIDATE — RETURN TO NULL`.

No terminal authorizes proof expansion, experiment, Idea, Program, abstract or
paper.  No terminal requests another reset-design phase.

## 10. Current non-authorization

This design names no domain, query synonym list, source, source lead, parent,
formulation, candidate, theorem or probe.  It runs no search or mathematics,
does not reopen DIMTRANS, and leaves every active scientific count at zero.
