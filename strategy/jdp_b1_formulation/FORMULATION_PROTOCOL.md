# JDP-B1-FORMULATION-A0 Formulation Protocol

Status: `FROZEN BEFORE NEW DERIVATION, ROUTE JUDGMENT, OR COLLISION SEARCH`  
Freeze time: `2026-08-13T21:12:25.6598683+08:00` (`Asia/Shanghai`)

## 1. Authority and phase boundary

The controlling PI decision is recorded verbatim:

> `ACCEPT DIRECT-BOUNTY-B1 TERMINAL A — B1-OP01 ADMITTED AS THE SOLE SOURCE-EXACT PARENT FOR FORMULATION AUDIT`

The authorized phase is:

> `JDP-B1-FORMULATION-A0 — SOURCE-EXACT TWO-FORK FORMULATION AND SINGLE-BRIDGE AUDIT`

This decision admits only the adversarial-context Joint-DP linear contextual-
bandit `T`-dependence residual for formulation audit. It creates no Idea,
candidate theorem, novelty claim, proof route, proof, kernel, probe, experiment
or paper. `B1-OP02` and `B1-OP03` remain inactive. DIMTRANS remains correct and
parked. Formal progress remains exactly 30%.

The immutable parent authorities at freeze are:

- DIRECT-BOUNTY-B1 protocol:
  `2BD34031C3C5238FF1D2519EC30007D9D8F9898989A3EFB6829FC79976D98C62`.
- B1 final selection:
  `31F74606E6F8A9B29BB2A1E0E9AD4DF2FF13814DE967A8B004AE9B506E270506`.
- B1 residual-gate audit:
  `84DA68572D6D3EB737C35F1B4531E96C4B5E77ED9A1BFBD1E7B728CF0494FB18`.
- B1-OP01 resolution audit:
  `75E4DB252A8D419898648689765E0120F88210D790927CB345372F17AF0B4DFE`.
- Pre-phase project state:
  `A20E60937526D1DC3E6691A1CA716037F437A0961FAC21F98AAB18DEC19B45FD`.

## 2. Frozen source-exact baseline

The detailed baseline must be transcribed into `FROZEN_MODEL.md` from the five
mandatory primary full texts after this protocol is frozen. At protocol level,
the following type is immutable:

1. finite-horizon linear contextual bandit with horizon `T`, ambient dimension
   `d`, and finite action count `K`;
2. at round `t`, the learner receives the current action/context set, selects
   one action, and observes only its stochastic reward;
3. the context/action-set sequence is in the official `arbitrary/adversarial`
   class; it may not be replaced by i.i.d., exchangeable, stationary or known-
   distribution contexts;
4. the private record contains the source-defined round data, including the
   context/action set and reward; JDP protects all action outputs except the
   current user's own action under one-round neighboring datasets;
5. performance is source-defined expected pseudo-regret against the best
   action in each observed context set;
6. no margin, gap, covariance lower bound, diversity, explorability,
   anti-concentration, known context law, future-context access, sparsity,
   special dimension, special action set, or fixed context family may be
   introduced;
7. any ambiguity over whether the official adversary is oblivious or
   non-anticipating/adaptive must be reported as an interface risk. It may not
   be silently strengthened or weakened;
8. the target quantity is a fully quantified minimax
   `R^*_JDP(T,d,K,epsilon,delta)` over source-legal learners and instances.

## 3. Exactly two formulation forks

The canonical batch contains exactly two forks and no successor/backfill:

- `JDP-B1-FU`: a polynomial-time source-exact upper theorem whose additive
  privacy term contains no positive power of `T`.
- `JDP-B1-FL`: a source-exact lower theorem whose additional privacy term
  genuinely grows with `T` in a nonempty regime and is not a restatement of
  nonprivate regret or a sum of lower bounds from different hard families.

No third formulation may be generated. A dead fork keeps its ID and is not
repaired, renamed, narrowed or replaced. Both cards must be labelled
`ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

## 4. Formulation-card schema

Each fork card must contain all 25 fields below:

1. exact theorem statement;
2. all quantifiers;
3. parameter regime;
4. source-interface match;
5. known theorem endpoints;
6. proposed controlling quantity;
7. ML consequence;
8. surprise;
9. tightness target;
10. required assumptions;
11. observability;
12. computational claim;
13. finite mathematical object;
14. proposed central lemma;
15. published upstream lemmas;
16. published downstream reductions;
17. every unproved logical edge;
18. proof-obligation DAG;
19. number of independent new bridges;
20. easiest falsifier;
21. boundary cases;
22. direct-collision risk;
23. theorem-drift risk;
24. ICLR paper story;
25. strongest Reviewer-2 rejection.

“Standard”, “routine”, “similar”, or “by reduction” is not a valid edge label
without a primary source, theorem/lemma number, and interface mapping.

## 5. Single-bridge criterion

A fork is single-bridge only if one central lemma `L` has complete inputs,
outputs, quantifiers and constants; has a finite negative certificate; and,
together with published exact theorems or fully written elementary algebra,
implies the main theorem. `L` may not bundle several unknown obligations.

After `L`, no new private mechanism, adaptive-design concentration theorem,
optimism/confidence lift, regret conversion, lower-bound embedding or privacy
composition theorem may remain.

For `FU`, at most one of the following may be new:

1. adversarial online estimation/design theorem;
2. JDP mechanism plus utility theorem;
3. estimator-to-bandit regret lift.

For `FL`, at most one of the following may be new:

1. source-model JDP information/estimation lower bound;
2. source-compatible contextual-bandit embedding.

A material `PUBLISHED-WITH-GAP` edge counts as another new bridge. Relabeling
multiple unknowns as one “framework” does not reduce the count.

## 6. Sequential fatal gates

Each fork is screened in this fixed order. The first `FAIL` is terminal for
that fork; later gates are `NOT REACHED`, and no repair is allowed.

1. exact source typing;
2. complete quantifiers;
3. nonvacuous parameter regime;
4. no hidden oracle;
5. no contradiction with known upper/lower;
6. no direct theorem collision;
7. finite falsifiable central lemma;
8. exactly one new bridge;
9. assumption realism;
10. consequence beyond constants/polylogarithms;
11. plausible tightness story;
12. ICLR paper floor.

An `UNDEFINED` dependency edge causes death at Gate 7. A second material
`NEW-BRIDGE` or `PUBLISHED-WITH-GAP` edge causes death at Gate 8.

## 7. Mandatory boundary tests

Both forks are tested at: `K=1`, `d=1`, `T=1`, `epsilon -> infinity`,
`epsilon -> 0`, `delta=0`, `delta>0`, constant action sets, repeated contexts,
orthogonal contexts, contexts fixed before interaction, contexts depending on
public action history, zero noise, high noise, the stochastic-context subclass,
and regimes where the proposed privacy term is dominated by nonprivate regret.

Additional tests:

- `FU` must be compatible with every known lower endpoint and may not hide a
  positive power of `T` in an unbounded determinant, condition number,
  effective dimension or data-dependent quantity.
- `FL` must not contradict Chen et al. on any stochastic-context hard family.
  Different nonprivate and privacy hard families yield only a `max` unless a
  joint family or a published direct-sum theorem is supplied.

A boundary contradiction is not patched by excluding that boundary unless
the official source already excludes it.

## 8. Collision-search scope and evidence rules

After freeze, at most 12 supplemental primary full texts may be added, only
from these exact target lineages:

- adversarial/private online linear regression;
- adaptive experimental design under DP;
- continual observation and tree aggregation;
- low-switching linear contextual bandits;
- JDP contextual/linear bandit lower bounds;
- adaptive-context privacy lower bounds;
- private confidence sequences;
- directly relevant fingerprinting, packing or change-of-measure results.

The five mandatory baseline works do not consume the cap. Each source record
must include version/date, full-text status, theorem/definition number or page,
input/access/quantifier/conclusion mapping, and exact relation to a dependency
edge. Abstracts, snippets, surveys, author claims and search non-hits cannot
support a terminal. A found central lemma that makes the main theorem a direct
corollary closes the fork by collision; it is not “a ready proof route.”

## 9. Dependency-DAG protocol

Every node and edge must remain separately visible and be labelled exactly one
of:

- `PUBLISHED-EXACT`;
- `PUBLISHED-WITH-GAP`;
- `ELEMENTARY-COMPLETE`;
- `NEW-BRIDGE`;
- `UNDEFINED`;
- `FALSE/COUNTEREXAMPLE`.

Each fork may contain at most one `NEW-BRIDGE`, counting every material
`PUBLISHED-WITH-GAP` as an additional new bridge. Nodes may not be merged to
evade this rule.

## 10. Selection rule

At most one fork survives; zero is valid. A fork reaches the selector only
after all 12 gates pass. If both pass, select by expected research value using
source-exact importance, theorem depth/surprise, single-bridge plausibility,
assumption realism, matching story, collision risk and CPU/theory feasibility;
ease of proof is not a criterion. A nonselected passing fork is inactive, not
mathematically false. If both forks need at least two independent bridges, the
entire B1-OP01 parent closes.

## 11. Legal terminals

Exactly one terminal must control:

1. `ONE SINGLE-BRIDGE FORMULATION SURVIVES — REQUEST PI AUTHORITY FOR BOUNDED KERNEL DESIGN`
2. `B1-OP01 CLOSES — BOTH FORKS REQUIRE MULTIPLE INDEPENDENT BREAKTHROUGHS`
3. `B1-OP01 CLOSES — FORMULATION COLLIDES OR FAILS SOURCE-EXACT TYPING`
4. `FORMULATION AUDIT INCONCLUSIVE — PARK WITHOUT CREDIT`

## 12. Prohibited actions and credit

No central-lemma proof, algorithm pseudocode, solver, enumeration, experiment,
complete hard-instance proof, Idea, novelty claim, abstract, paper or automatic
kernel authorization is permitted. No formal percentage increase is allowed.
All formulation artifacts receive scientific, novelty, proof, Idea, Program
and paper credit zero.

## 13. Freeze/hash/amendment rule

The canonical SHA-256 of this file is computed immediately after creation and
recorded externally in `DECISION_LOG.md`, avoiding self-reference. From that
moment the file is immutable. Any unavoidable clerical correction must be an
append-only, timestamped amendment stating the reason and full observation
state; it may not change the baseline, forks, schema, gates, boundary tests,
source cap, selection or terminals. No amendment is planned.
