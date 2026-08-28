# Phase 2 G07 Controlled Idea Generation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and adversarially filter a seven-program G07 research portfolio without selecting a winner or beginning proof, experiments, manuscript writing or Idea Tournament.

**Architecture:** Freeze the anchor setting first, draft seven fully quantified speculative cards, then subject them to targeted collision search, consistency, pairwise distinctness and branch-specific ICLR gates. Failed cards remain auditable and are not replaced; only gate-passing cards enter the future Tournament input list.

**Tech Stack:** Markdown research ledgers, official/arXiv/PMLR/OpenReview primary sources, local RLJ PDF text extraction, BibTeX, PowerShell read-only validation.

## Global Constraints

- Seven is a generation target, not a survival quota; no replacement cards.
- Exact upper/lower retain the frozen Golowich--Moitra assumptions without hidden strengthening.
- Every candidate theorem is labeled `SPECULATIVE — NOT PROVED` and includes explicit quantifiers, rates and computational status.
- Three characterization cards use distinct mechanisms: decision margin, coverage cancellation, and version-space disagreement/information geometry.
- Interpolation must change the misspecification exponent nontrivially as comparator optimality slack tends to zero.
- Complexity separation dies unless a credible oracle/reduction/hardness foundation survives targeted search.
- No ranking, winner, complete proof, experiment or manuscript.
- `PROJECT_STATE.md` is modified last.

---

### Task 1: Freeze the scientific baseline and candidate lifecycle

**Files:**
- Create: `ideas/G07_FROZEN_BASELINE.md`
- Modify: `ideas/IDEA_POOL.md`

**Interfaces:**
- Consumes: `PROJECT_STATE.md`, anchor Assumptions 2.1--2.3, Definition 2.2, Theorems 3.1/4.1.
- Produces: immutable baseline fields referenced verbatim by every card; seven initial candidate IDs and lifecycle statuses.

- [ ] **Step 1:** Record the ten frozen baseline items and a forbidden-assumption table.
- [ ] **Step 2:** Define assumption-delta syntax: `NONE`, `CHARACTERIZATION PARAMETER ONLY`, or an explicit additional condition that forfeits exact-setting status.
- [ ] **Step 3:** Initialize `IDEA_POOL.md` with G07-I01 through G07-I07, names, answer types and `UNDER GENERATION` status; do not rank.
- [ ] **Step 4:** Verify the baseline contains the exact unsquared uniform IBE, offline tuple model and feature-mean coefficient, and does not add policy/model access.

### Task 2: Draft seven falsifiable research cards

**Files:**
- Create: `ideas/G07_IDEA_CARDS.md`

**Interfaces:**
- Consumes: frozen baseline and the proof-dependency audit.
- Produces: seven cards with all 25 fields and precise speculative theorem statements.

- [ ] **Step 1:** Draft G07-I01, `One-Sided Optimality Certificates`, as the sole exact-setting linear-upper program using optimality-aware version-space certificates rather than arbitrary-policy smoothing.
- [ ] **Step 2:** Draft G07-I02, `Mean-Cancelled Optimal Hard Family`, as the sole exact-setting square-root-lower program using statewise hidden optimal actions whose uncovered feature directions cancel in the optimal occupancy mean.
- [ ] **Step 3:** Draft G07-I03, `Optimal-Action Margin Exponent`, characterizing rates through a Tsybakov-style distribution of optimal action gaps near zero.
- [ ] **Step 4:** Draft G07-I04, `Conditional-versus-Mean Coverage Boundary`, characterizing when feature-mean coverage hides statewise decision directions through cancellation.
- [ ] **Step 5:** Draft G07-I05, `Optimal-Policy Disagreement Modulus`, characterizing observationally indistinguishable low-IBE models through version-space disagreement rather than a final value-error definition.
- [ ] **Step 6:** Draft G07-I06, `Approximate-Optimality Exponent Interpolation`, with a non-additive rate candidate such as a jointly testable function of unsquared IBE and comparator optimality slack, and state the finite-instance falsification criterion.
- [ ] **Step 7:** Draft G07-I07, `Information-versus-Polynomial-Time Optimality`, with explicit learner/oracle models and an immediate kill condition if no credible hardness basis is found.
- [ ] **Step 8:** Run a structural scan confirming every card contains fields 1--25, `SPECULATIVE — NOT PROVED`, assumption delta, falsification test, kill floor and failure probability.

### Task 3: Run targeted preliminary collision checks

**Files:**
- Modify: `ideas/G07_IDEA_CARDS.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: only new formulations introduced by I03--I07 and the mechanism introduced by I02.
- Produces: primary-source collision notes and verified bibliographic entries for new sources.

- [ ] **Step 1:** Search optimal-action/Tsybakov margin conditions in offline RL, approximate DP and misspecified control; normalize gap and error definitions.
- [ ] **Step 2:** Search feature-mean versus covariance/conditional coverage, cancellation and occupancy geometry in offline RL.
- [ ] **Step 3:** Search disagreement coefficients, decision-estimation coefficients, partial identification and optimal-policy ambiguity in offline RL.
- [ ] **Step 4:** Search approximately optimal comparator misspecification phase transitions; reject any result that is only additive comparator regret.
- [ ] **Step 5:** Search computational hardness under Bellman completeness/low IBE and precise oracle separations; kill I07 if only generic RL hardness is found.
- [ ] **Step 6:** Add only verified new identities to BibTeX and mark the check preliminary rather than claiming novelty.

### Task 4: Apply consistency and generation-stage kill gates

**Files:**
- Create: `ideas/G07_CONSISTENCY_CHECKS.md`
- Create or modify: `ideas/KILLED_IDEAS.md`
- Modify: `ideas/G07_IDEA_CARDS.md`

**Interfaces:**
- Consumes: seven theorem statements and collision findings.
- Produces: 14 required checks per card, corrected statements or explicit `FAILED AT GENERATION` records.

- [ ] **Step 1:** Check every card against anchor Theorems 3.1/4.1 and online low-IBE results.
- [ ] **Step 2:** Check squared-error conventions, zero-IBE, infinite-data, full-coverage, $H=1$, $d=1$, extreme coverage and nonunique-optimum boundaries.
- [ ] **Step 3:** Check observability of every algorithm input, optimality/coverage of every lower family, noncircularity of every characterization and separation of statistical/misspecification terms.
- [ ] **Step 4:** Kill rather than rhetorically repair any theorem that needs a forbidden assumption, is a known corollary, or lacks a credible complexity basis.
- [ ] **Step 5:** Preserve every dead card in both the card file and `KILLED_IDEAS.md`; do not generate replacements.

### Task 5: Audit distinctness and ICLR acceptance bars

**Files:**
- Create: `ideas/G07_DISTINCTNESS_AUDIT.md`
- Create: `ideas/G07_ACCEPTANCE_TARGETS.md`
- Modify: `ideas/G07_IDEA_CARDS.md`
- Modify: `ideas/KILLED_IDEAS.md`

**Interfaces:**
- Consumes: post-consistency candidate set.
- Produces: all 21 pairwise comparisons for seven initial cards, duplicate/merge decisions, and branch-specific `KILL BELOW THIS BAR` rules.

- [ ] **Step 1:** Complete the pairwise table for every initial pair, including dead cards, and mark whether conclusions, mathematical objects and successful contributions differ.
- [ ] **Step 2:** Merge or kill proof-route duplicates, reparameterizations, direct corollaries and superficial hard-family variants.
- [ ] **Step 3:** Define minimum ICLR main results for linear upper, square-root lower and characterization branches, including matching/separation expectations and unacceptable workshop-level residuals.
- [ ] **Step 4:** Apply those bars to surviving cards; cards below the bar become `FAILED AT GENERATION`.

### Task 6: Finalize the portfolio index and project decisions

**Files:**
- Modify: `ideas/IDEA_POOL.md`
- Modify: `DECISION_LOG.md`
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: final statuses from Tasks 4--5.
- Produces: unranked Tournament input set, killed-card list and Phase 2 state.

- [ ] **Step 1:** Update `IDEA_POOL.md` to index only IDs, names, types and final generation statuses.
- [ ] **Step 2:** Record Phase 2 portfolio-generation and kill decisions in `DECISION_LOG.md` without choosing a preferred idea.
- [ ] **Step 3:** Update `PROJECT_STATE.md` last: current phase remains Idea Generation, list generated/dead/surviving cards, state no main direction selected, and name Idea Tournament as the next bottleneck.

### Task 7: Verify the complete Phase 2 deliverable

**Files:**
- Read-only verification of every artifact above.

**Interfaces:**
- Consumes: all Phase 2 artifacts.
- Produces: an evidence-backed pass/fail report; no silent fixes after `PROJECT_STATE.md` unless it is rewritten last again.

- [ ] **Step 1:** Count initial cards, required fields, theorem labels, consistency rows and pairwise comparisons.
- [ ] **Step 2:** Confirm every failed card appears in `KILLED_IDEAS.md` and no survivor failed a gate.
- [ ] **Step 3:** Confirm no ranking, correctness claim, proof, experiment or Tournament execution appears.
- [ ] **Step 4:** Validate BibTeX key uniqueness and balanced entry braces.
- [ ] **Step 5:** Confirm `PROJECT_STATE.md` is newer than all other required artifacts and report exact verification counts.
