# SRD-1 Research-Strategy Audit Protocol

**Status:** `FROZEN BEFORE PROCESS CONCLUSION, STRATEGY RANKING OR HISTORICAL BACKTEST`  
**Freeze time:** `2026-08-09T15:33:49.0450146+08:00`  
**Phase:** `SRD-1 — Research-Strategy Failure Analysis and Discovery-Policy Tournament`

This protocol audits how research directions are discovered and screened.  It
does not alter any scientific disposition, generate a research idea, revive an
old ID, authorize Phase 1R4, or lower the ICLR minimum bar.

## 1. Historical sample and unit of analysis

The closed, fixed historical sample is:

1. the nine first-round gap records `G01`--`G09`, including early broad
   directions recorded in the first frontier ledger;
2. all seven G07 ideas `G07-I01`--`G07-I07`, including generation failures,
   Phase 3A outcomes and the Phase 3B I01-versus-null decision;
3. all ten Round 2 fronts `P-R2-01`--`P-R2-10`, the three admitted mapping
   records `R2-G01`--`R2-G03`, and their Phase 1R2.5 dispositions;
4. all twelve Round 3 fronts `F01`--`F12`, including the five full records
   `R3-S01`--`R3-S05` and seven pre-record closures.

The unit is a *research object at a decision stage*, not a topic name.  If one
ID was tested at multiple stages, its first failing gate, later confirming
evidence and investment after the first warning are recorded separately.  A
later finding may evaluate an earlier decision but may not be substituted for
the evidence actually available at that time.

## 2. Frozen failure taxonomy

Every recorded failure receives one primary class and any applicable secondary
classes from this closed taxonomy:

- `PROBLEM-IDENTITY`
- `ML-SIGNIFICANCE`
- `QUANTIFIER-MISMATCH`
- `NONOBSERVABLE-CONDITION`
- `HIDDEN-ORACLE`
- `TAUTOLOGICAL-FORMULATION`
- `DIRECT-COLLISION`
- `STANDARD-MATHEMATICS`
- `NO-FINITE-DISCRIMINATOR`
- `DOUBLE-BRIDGE`
- `PROOF-ROUTE-FAILURE`
- `COMPUTATIONAL-REALIZATION`
- `NO-PAPER-FLOOR`
- `COMPUTE-DEPENDENCE`
- `PROCESS-STAGE-ERROR`

`PROCESS-STAGE-ERROR` is not a scientific reversal.  It denotes that a cheaper
decision-changing probe plausibly belonged earlier or that evidence was
requested at a stage where the relevant mathematical object could not yet
exist.

## 3. Failure-funnel coding rule

For every item the funnel must record exactly these fields: `ID`, `Research
object`, `Entry stage`, `First failing gate`, `Later confirmed failures`,
`Failure class`, `Evidence at decision`, `Evidence learned later`, `Cheapest
decisive probe`, `Was run`, `Premature-investment risk`, `Premature-kill risk`,
`Current disposition unchanged`, and `Process lesson`.

Risk labels are qualitative only: `HIGH`, `MEDIUM`, `LOW`, or `UNKNOWN`.  They
describe process exposure, not probabilities of theorem truth.  “Was run” must
distinguish `YES BEFORE DECISION`, `YES LATER`, `PARTIAL`, and `NO`.

Aggregate statistics must report:

- item counts first stopped by each gate or failure class;
- how many early decisions were later confirmed by independent evidence;
- how many decisions lacked an independent mathematical probe at the time;
- how many directions received deep investment that a cheaper earlier probe
  plausibly could have avoided; and
- how many items may not have received their cheapest probe because of gate
  order.

Counts must state their denominator and coding convention.  Ambiguity is
reported, not resolved to improve a strategy's result.

## 4. Gate-stage audit

The audit covers eleven gate families: phenomenon validity, theorem anchoring,
quantifier coherence, observability, computational integrity, finite
discriminator, single-breakthrough, two-sided value, paper floor, collision,
and expected-value/null comparison.

For each gate the audit must answer:

1. What defect is the gate intended to catch?
2. What evidence is admissible?
3. At what earliest stage can that evidence exist?
4. Is the gate a hard kill, a soft warning or a trigger for a bounded probe?
5. What is its observed false-positive mode?
6. What is its observed false-negative mode?
7. What cheaper proxy, if any, can be used earlier?
8. What later audit must confirm an early decision?
9. Where should the gate sit in the redesigned pipeline?

A hard gate is permitted only when failure is witnessed by a same-object
counterexample, quantifier contradiction, nonnative input, unavoidable oracle,
direct theorem collision, or a complete-paper floor contradiction.  Mere
difficulty, lack of a ready proof, or an unexecuted conjectured probe cannot be
encoded as a scientific kill.

## 5. False-positive and false-negative definitions

- **Gate false positive / premature kill:** a direction is stopped even though
  the decision-time record contains no same-object fatal witness, and a bounded
  native probe could plausibly have produced decision-changing evidence without
  first solving the full theorem.
- **Gate false negative / premature investment:** a direction is allowed into a
  materially deeper stage although a cheaper decision-time-accessible probe
  would already have exposed the ultimately decisive defect.
- **Confirmed correct stop:** later independent mathematical or source-level
  evidence supports the same failure on the same object and access model.
- **Unknown:** no independent later evidence exists.  Continued closure is not
  counted as confirmation by itself.

No historical outcome is treated as ground-truth theorem impossibility merely
because the project eventually parked or killed it.

## 6. Special audit of G7, G8 and G9

### G7 circularity audit

For each `R3-S01`--`R3-S05`, run a counterfactual record in which G7 is marked
`UNRESOLVED`, not passed.  Specify the smallest native proof kernel or
countermodel probe, its bounded cost, success and failure interpretations, and
whether the record should remain open *only until that probe*.  The audit may
find that G7 was a valid close, a mistimed hard gate, or a correct warning with
the wrong action.  It may not revive the ID or change its disposition.

The audit must distinguish:

- two independently necessary discoveries already established by the input
  mismatch;
- one unknown bridge plus routine consequences;
- one mathematical object whose positive and negative branches are both
  informative; and
- an appealing story with no finite native object.

### G8 asymmetry audit

Two-sided value is separated into: positive-theorem value, certified
counterexample value, access-boundary value, collision-only value, and
diagnostic-only value.  A negative branch is not required to mirror the
positive branch, but must have a same-access statement and a paper-scale floor.
“Failure teaches something” is insufficient.

### G9 completeness audit

The paper-floor gate must distinguish: theorem-kernel floor, formulation paper
floor, empirical-audit floor, short-note floor, and no publishable floor.  A
direction is not killed early solely because its final complete-paper package
is not yet specified.  It is killed when every plausible one-breakthrough
outcome is already occupied, nonnative, standard, or below the frozen ICLR bar.

## 7. Candidate strategy set

Exactly five strategy specifications will be frozen before backtesting:

- `S0` current conjunctive pipeline;
- `S1` deep vertical theorem-lineage audit;
- `S2` counterexample-first belief audit;
- `S3` bounded proof-kernel portfolio;
- `S4` method--problem matching.

No sixth strategy or result-dependent hybrid may be introduced after backtest.
The final choice may name exactly one primary strategy and at most one secondary
safeguard; it may not average or concatenate all five.

## 8. Historical backtest design

The mandatory cases are `G07/I01`, `R2-G01`--`R2-G03`, `R3-S01`--`R3-S05`,
and at least three clearly weak directions rejected early in the first or
second frontier scans.

For every strategy and case, the backtest has two passes:

1. **Time-honest pass:** expose only the evidence recorded before or at the
   historical decision point.  Predict next action, cheapest probe, maximum
   investment and kill condition.
2. **Known-result comparison:** reveal later evidence and judge whether the
   predicted action would have avoided premature investment without suppressing
   a bounded high-value probe.

The comparison criteria are frozen as:

1. native research-object fidelity;
2. quality of cheap decision-changing evidence;
3. premature-kill control;
4. premature-investment control;
5. collision control;
6. quantifier/observability integrity;
7. computational integrity;
8. preservation of ML significance;
9. preservation of the ICLR paper floor; and
10. total audit burden under low-compute constraints.

Each judgment uses only `STRONG`, `MODERATE`, `WEAK`, or `UNKNOWN` confidence,
with a one-sentence evidence basis.  No fabricated numeric probability or
simple score average is permitted.

## 9. Hindsight-leakage controls

- The first pass must quote or cite only artifacts that existed by the recorded
  decision stage.
- Later proof failures, collisions and quantifier repairs belong only in the
  second pass.
- A strategy does not earn credit for naming the exact later failure unless its
  frozen rules would have triggered the relevant probe from decision-time
  evidence.
- A strategy is not penalized for keeping an item provisionally open when it
  caps investment and prespecifies a decisive probe.
- “No counterexample found,” search exhaustion, and final disposition are never
  positive evidence for theorem truth.
- Ambiguous timestamps or evidence order are labeled `UNKNOWN` and excluded
  from claimed wins.

## 10. Final selection rule

Priority is lexicographic rather than averaged:

1. preserve expected research value under the frozen ICLR bar;
2. obtain cheap, native, decision-changing evidence;
3. minimize premature kills of high-risk/high-value programs;
4. minimize premature investment in invalid objects;
5. control collision and protect ML significance;
6. maintain low-compute feasibility and bounded portfolio cost.

A strategy is selectable only if it has a complete operational specification,
survives the process red team, improves at least one observed process failure,
does not materially worsen an unmitigated failure class, and explains both how
it prevents another G07-style deep-investment trap and how it prevents Round-3
proof-kernel starvation.  A secondary safeguard is allowed only for one named
residual failure mode and may not change the primary discovery unit.

## 11. Legal terminal decisions

The final decision must be exactly one of:

1. `ADOPT S0 — RETAIN CURRENT CONJUNCTIVE PIPELINE`
2. `ADOPT S1 — DEEP VERTICAL THEOREM-LINEAGE AUDIT`
3. `ADOPT S2 — COUNTEREXAMPLE-FIRST BELIEF AUDIT`
4. `ADOPT S3 — BOUNDED PROOF-KERNEL PORTFOLIO`
5. `ADOPT S4 — METHOD–PROBLEM MATCHING`
6. `NO STRATEGY IS ADEQUATELY JUSTIFIED — REQUIRE PI REDESIGN`

No decision authorizes Phase 1R4, frontier search, Idea Generation, proof,
experiment, paper writing, old-ID revival or scientific-disposition changes.

## 12. Amendment rule

This file is immutable after hashing.  Any correction must be appended as a
dated amendment that records the old and new hash, exact reason, affected rule,
and whether any backtest, strategy comparison, red-team conclusion or final
selection had already been observed.  Adverse results, sparse survival or an
inconvenient terminal outcome are not valid reasons to relax a rule.

## Amendments

None at freeze.
