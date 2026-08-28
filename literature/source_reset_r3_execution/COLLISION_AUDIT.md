# R3-S3 Survivor-Specific Collision Audit

## 1. Scope and budget state

- Card audited: `R3C-01`.
- Audit time: `2026-08-11T16:36:22.4317480+08:00`.
- Entry condition: `R3C-01` had not failed `G1`, `G2`, `G3`, `G4`, `G6`, or
  `G8` in the fixed order.
- Collision templates instantiated: `C1A` and `C1B` only.
- Discovery formulations already used: `18`.
- Collision formulations used: `2`.
- Total formulations used: `20/24`.
- Primary full-text attempts before collision: `12/12`.
- Primary full-text attempts during collision: `0`; none was legally available.
- Templates `C2A`, `C2B`, `C3A`, and `C3B` are void because Card slots 2 and
  3 are empty. They do not return to discovery.

## 2. Mechanical formulations

### C1A — exact lemma name plus conclusion metric

Executed semantic string:

`"quantitative endogenous exploration" REINFORCE "high-probability average suboptimality" theorem`

Restricted locator domains were the eligible official proceedings, PMLR,
JMLR, and OpenReview sites. Results were dominated by irrelevant uses of
REINFORCE estimators and did not expose a title claiming the exact lemma and
metric. This is a search non-hit, not evidence of novelty or noncollision.

### C1B — closest theorem terms plus synonym and native class

Executed semantic string:

`"softmax REINFORCE" "burn-in" finite-horizon MDP constant learning rate sample complexity`

The results exposed generic policy-gradient and short-burn-in references,
including a conference-submission locator whose search excerpt listed softmax
policy-gradient rate ancestors. The excerpt did not establish that paper's
input, update, learning-rate quantifier, deterministic-burn-in statement, or
average-suboptimality conclusion. With zero remaining full-text budget, it
could not be promoted to scientific evidence or excluded as a collision.

## 3. Field-level comparison that could be completed

The successfully read nearest primary paper, Robertson et al. (NeurIPS 2025),
matches the Card on trajectory-only tabular access, unmodified softmax
REINFORCE, finite horizon, and constant-rate quantification. It differs on the
frozen residual: its Appendix-E rate starts after an unspecified sufficiently
large random time, whereas `R3C-01` asks for a deterministic,
parameter-explicit `(1-delta)` transient bound and a high-probability
finite-sample conclusion. This establishes a residual relative to the source;
it does not establish novelty relative to the current lineage.

The required current-lineage comparisons against every locator could not be
completed for:

- exact native update and trajectory access;
- class and unique-gap/reachability predicates;
- learning-rate, horizon, and confidence quantifiers;
- deterministic versus random burn-in;
- the endogenous-exploration lemma;
- high-probability average-suboptimality conclusion;
- whether the result is a direct theorem, equivalent formulation, or standard
  reduction.

## 4. Collision disposition

`G7 FAIL — CURRENT THEOREM-LINEAGE COLLISION NOT EXCLUDED WITH PRIMARY FULL-TEXT EVIDENCE.`

No direct collision was certified. Equally, no noncollision was certified.
The binding reason is the pre-registered `12/12` full-text cap. Search non-hit
has zero novelty credit, and the Card cannot be kept alive by uncertainty.

