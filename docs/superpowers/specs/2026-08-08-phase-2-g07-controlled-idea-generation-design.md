# Phase 2 G07 Controlled Idea Generation — Design

**Date:** 2026-08-08  
**Approval:** Research PI approved the balanced seven-program composition and directed immediate execution without another combination-level approval gate.

## Objective

Generate a falsifiable, mutually competing research portfolio for G07 without selecting a winner, attempting a complete proof, running experiments or entering Idea Tournament. Seven is the generation target, not a survival quota.

## Frozen scientific scope

The exact-setting candidates retain the Golowich--Moitra finite-horizon, known-linear-feature, unsquared uniform IBE, offline-tuple and feature-mean single-policy-coverage setting, with a globally optimal comparator unknown to the learner. No generative access, all-policy/action coverage, policy completeness, model realizability, exact $Q^\star$ realizability or true Bellman oracle may be inserted.

## Portfolio architecture

Generate exactly these seven initial cards:

1. one exact-setting linear-upper program;
2. one exact-setting square-root-lower program;
3. three characterization programs controlled by genuinely different mathematical mechanisms;
4. one nontrivial approximately-optimal-comparator interpolation program;
5. one statistical--computational separation program with an explicit complexity model.

The three characterization cards must not be reparameterizations or routine coverage/realizability/completeness strengthenings. Each must distinguish known regimes and yield a different kind of structural conclusion.

## Candidate lifecycle

Each card receives a precise `SPECULATIVE — NOT PROVED` theorem and all 25 required fields. It then passes through, in order:

1. assumption-delta audit;
2. known-result and boundary consistency checks;
3. targeted preliminary collision search for genuinely new formulations only;
4. pairwise distinctness audit;
5. branch-specific ICLR minimum-bar audit.

Any failure produces `FAILED AT GENERATION`, remains documented in the card file, and is appended to `ideas/KILLED_IDEAS.md`. No replacement is generated to restore the count.

## Special kill rules

- Kill the interpolation card if its conclusion is only the anchor bound plus comparator suboptimality, or follows directly from performance difference.
- Kill the complexity-separation card unless a credible oracle/reduction/hardness basis and a precise learner model can be stated.
- Exact upper/lower lose exact-setting status if they introduce any forbidden stronger assumption.
- Merge or kill cards that differ only by proof route, constants, logarithms, superficial gadgets or a reparameterized control quantity.
- Only cards passing theorem precision, consistency, realism, collision, distinctness and ICLR bar may appear as Tournament inputs.

## Artifacts

Create or update:

- `ideas/IDEA_POOL.md`
- `ideas/G07_FROZEN_BASELINE.md`
- `ideas/G07_IDEA_CARDS.md`
- `ideas/G07_CONSISTENCY_CHECKS.md`
- `ideas/G07_DISTINCTNESS_AUDIT.md`
- `ideas/G07_ACCEPTANCE_TARGETS.md`
- `ideas/KILLED_IDEAS.md` when at least one candidate dies
- `literature/SOURCE_LEDGER.md`
- `literature/references.bib`
- `DECISION_LOG.md`
- `PROJECT_STATE.md`, updated last

## Verification

Before completion, verify that all initial cards have 25 fields and an explicit theorem label; every survivor passes all gates; every dead card appears in the killed ledger; all surviving pairs are nonduplicate; BibTeX keys are unique; no file ranks ideas or claims a theorem is true; and `PROJECT_STATE.md` is the last updated artifact.

## Phase boundary

The output remains in Idea Generation. The next bottleneck is Idea Tournament using only gate-passing cards. No ranking, champion selection, proof program, experiment or manuscript begins in this phase.
