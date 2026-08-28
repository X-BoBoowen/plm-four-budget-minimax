# Phase 1.5 Formulation-Level Collision Audit Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Adversarially determine whether G01–G09 are closed, too weak, insufficiently verified, or sufficiently cleared for a later Idea Generation decision, without designing theorems or beginning proofs.

**Architecture:** `FORMULATION_DICTIONARY.md` defines a common translation schema; per-gap files in `literature/audits/` hold theorem-level evidence; `CITATION_GRAPH.md` records backward, forward and author-lineage searches; `COLLISION_AUDIT.md` aggregates only decisions supported by those files. Existing ledgers are corrected incrementally, and `PROJECT_STATE.md` is rewritten last.

**Tech Stack:** Markdown, BibTeX, official proceedings/OpenReview/arXiv/Crossref endpoints, primary PDFs, pdfplumber/pypdf, PowerShell and bundled Python 3.12 for structural validation only.

## Global Constraints

- Treat the date as 2026-08-08 and inspect 2024–2026 forward citations and current venue status.
- Preserve historical files and revise claims incrementally; do not delete prior judgments.
- Do not enter Idea Generation, state a candidate theorem, begin proof attempts or draft paper prose.
- Search snippets discover sources but cannot establish theorem relations.
- A disposition-changing source requires definition/theorem/section/page-level inspection; inaccessible content is `HOLD-UNVERIFIED`.
- Apply the same survival standard to all nine gaps and accept zero survivors.
- Separate identity verification, publication-status verification and content verification.
- The workspace is not a Git repository; commit steps are inapplicable and are replaced by dated validation snapshots.

---

### Task 1: Freeze the audit schema and correction baseline

**Files:**
- Create: `literature/FORMULATION_DICTIONARY.md`
- Create: `literature/CITATION_GRAPH.md`
- Create: `literature/COLLISION_AUDIT.md`
- Create: `literature/audits/G01.md` through `literature/audits/G09.md`
- Modify: `DECISION_LOG.md`

**Interfaces:**
- Consumes: the Phase 1 state, nine gap claims and the PI correction notice.
- Produces: identical formulation and theorem-evidence fields for Tasks 2–7.

- [ ] **Step 1:** Create the audit directory and files with substantive schemas, including mathematical object, access model, hypothesis class, assumptions, coverage/shift/noise/feedback, comparator, metric, rate, computation, consequence and synonym distinctions.
- [ ] **Step 2:** In each G01–G09 file, freeze the Phase 1 claim, write its falsifying proposition, list at least four formulation query families, two neighboring communities and the ten survival gates.
- [ ] **Step 3:** Mark G06’s former confidence as retracted pending the four mandated papers; mark G07’s former “data geometry” wording as overbroad pending exact restoration.
- [ ] **Step 4:** Record the PI corrections and no-sunk-cost adjudication rule in `DECISION_LOG.md`.
- [ ] **Step 5:** Validate that all nine files expose exactly the same mandatory evidence fields and disposition vocabulary.

### Task 2: G06 mandated four-paper full-text collision audit

**Files:**
- Modify: `literature/audits/G06.md`
- Modify: `literature/CITATION_GRAPH.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: arXiv 2501.11413, 2512.07770, 2602.16537 and 2606.14909 plus the existing conformal corpus.
- Produces: theorem-level comparison of validity, set size/informativeness, shift, feedback and minimax regret.

- [ ] **Step 1:** Verify exact metadata and publication status for all four mandated records using arXiv plus official venue/author metadata when available.
- [ ] **Step 2:** Download/open each primary PDF and locate definitions, main theorems, lower bounds, regret guarantees, coverage/risk targets, set-size terms, shift models and feedback structures with page/section numbers.
- [ ] **Step 3:** Compare each result against G06 under identical metric and information structure; classify equivalent, stronger, weaker, incomparable or adjacent with a written reason.
- [ ] **Step 4:** Test whether set size is already an admissible risk/loss in CRC or online regret, whether the 2026 training-conditional minimax result covers the desired frontier, and whether feedback shift changes the mathematical object.
- [ ] **Step 5:** Assign `CLOSED/KILL`, `DEMOTE`, `HOLD-UNVERIFIED` or `SURVIVE-TO-IDEA-GENERATION`; do not preserve G06 through stacked special assumptions.

### Task 3: G07 formal-publication and mathematical-fork restoration

**Files:**
- Modify: `literature/audits/G07.md`
- Modify: `literature/CITATION_GRAPH.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: the RLC 2024 official paper/PDF and related offline-RL literature.
- Produces: an exact source-faithful open fork and an adversarial significance verdict.

- [ ] **Step 1:** Replace the arXiv-only record with the official Reinforcement Learning Journal/RLC 2024 article metadata while retaining the arXiv identifier.
- [ ] **Step 2:** From the official PDF, transcribe the exact definitions of inherent Bellman error and coverage coefficient, comparator guarantee, upper/lower theorem numbers and rate dependence, with pages/sections.
- [ ] **Step 3:** Explain exactly where and why the lower-bound comparator is not an optimal policy, without broadening the authors’ question.
- [ ] **Step 4:** Search forward citations, author follow-ups, optimal-policy concentrability, misspecified MDPs, approximate dynamic programming, Bellman completeness and linear-versus-square-root approximation dependence through 2026.
- [ ] **Step 5:** Evaluate direct closure, stronger-assumption closure, simple lower-bound modification, classical full-coverage implication, technical narrowness and ICLR significance; assign one disposition.

### Task 4: Uniform adversarial audits for G01–G05

**Files:**
- Modify: `literature/audits/G01.md` through `literature/audits/G05.md`
- Modify: `literature/CITATION_GRAPH.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: existing closest works plus at least four query families and two neighboring communities per gap.
- Produces: theorem-level evidence matrices and defensible dispositions.

- [ ] **Step 1:** For G01 search meta-learning, empirical Bayes, task mixtures, OOD/domain generalization and adaptive model selection; inspect all disposition-critical papers.
- [ ] **Step 2:** For G02 search noisy ranking, best-of-n, adaptive sampling, multiple testing, imperfect evaluators and operations research; distinguish empirical phenomena from formal guarantees.
- [ ] **Step 3:** For G03 search nonlinear ICA, multiview identifiability, perturbation stability, errors-in-variables and latent minimax theory; resolve or hold the anonymous 2026 manuscript.
- [ ] **Step 4:** For G04 search random-matrix double limits, finite-width corrections, lazy/mean-field transitions and joint sample-width asymptotics; normalize the definition of feature learning and prediction error.
- [ ] **Step 5:** For G05 search stochastic interpolants, SDE/transport complexity, singular-measure estimation and score/vector-field estimation; test whether a common metric yields a real separation or only bookkeeping.
- [ ] **Step 6:** For each gap record backward anchors, 2024–2026 forward citations, author extensions, theorem-level relations, residual significance and one disposition.

### Task 5: Uniform adversarial audits for G08–G09

**Files:**
- Modify: `literature/audits/G08.md`
- Modify: `literature/audits/G09.md`
- Modify: `literature/CITATION_GRAPH.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: recursive-data and preference-learning closest works plus neighboring-community results.
- Produces: theorem-level evidence matrices and dispositions for the remaining gaps.

- [ ] **Step 1:** For G08 search robust contamination, adaptive filtering, sequential recursion, rare-event estimation and data-refresh processes; test whether verifier assumptions manufacture the residual.
- [ ] **Step 2:** For G09 search discrete choice, dueling bandits, ranking under misspecification, off-policy preference learning and partial identification; translate utility, ranking and policy-value targets separately.
- [ ] **Step 3:** Record backward anchors, 2024–2026 forward citations, author extensions, theorem relations, residual significance and one disposition for each gap.

### Task 6: Publication-status and citation-graph correction

**Files:**
- Modify: `literature/references.bib`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/CITATION_GRAPH.md`
- Modify: `literature/SEARCH_LOG.md`

**Interfaces:**
- Consumes: all disposition-critical sources found in Tasks 2–5.
- Produces: corrected BibTeX and separate identity/status/content grades.

- [ ] **Step 1:** Verify official status for every source that changes a disposition and convert published records to `@inproceedings` or `@article` with official URL/venue fields.
- [ ] **Step 2:** Preserve preprint/submission/workshop distinctions and mark unresolved venue status `STATUS-UNCERTAIN`.
- [ ] **Step 3:** Record backward, forward, author-lineage and renaming/version edges with access dates and query routes.
- [ ] **Step 4:** Append exact query families, access failures, full-text holds and metadata discrepancies to `SEARCH_LOG.md`.
- [ ] **Step 5:** Run duplicate identifier/title/key checks and report verified, warning, needs-fix and unresolved totals without equating identity with publication status.

### Task 7: Triage synthesis and historical-ledger correction

**Files:**
- Modify: `literature/COLLISION_AUDIT.md`
- Modify: `literature/FORMULATION_DICTIONARY.md`
- Modify: `literature/GAP_LEDGER.md`
- Modify: `literature/CLOSEST_WORK.md`
- Modify: `literature/LITERATURE_MAP.md`
- Modify: `DECISION_LOG.md`

**Interfaces:**
- Consumes: the nine per-gap dossiers and corrected source/status evidence.
- Produces: a cross-gap disposition table and updated project judgments.

- [ ] **Step 1:** Aggregate only evidence-backed dispositions and decisive theorem relations; retain `HOLD-UNVERIFIED` wherever access or translation is incomplete.
- [ ] **Step 2:** Apply all ten survival gates to any provisional survivor and record a pass/fail reason for every gate.
- [ ] **Step 3:** Revise G06/G07 confidence and wording, append rather than erase Phase 1 history, and mark each G01–G09 status in `GAP_LEDGER.md`.
- [ ] **Step 4:** Update closest-work and frontier summaries where new results overturn earlier confidence or significance.
- [ ] **Step 5:** Record killed/demoted gaps only in literature and decision files; leave formal idea files unchanged.

### Task 8: Final scientific and structural audit

**Files:**
- Modify as needed: all Phase 1.5 Markdown/BibTeX files
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: all completed evidence matrices and dispositions.
- Produces: a PI-ready state that can be audited without chat context.

- [ ] **Step 1:** Check that G06 has four complete theorem-level records and G07 has formal status plus exact open-fork restoration.
- [ ] **Step 2:** Verify every G01–G09 file has four query families, two neighboring communities, backward/forward/author search, theorem-level evidence and one allowed disposition.
- [ ] **Step 3:** Check all survivor gates; reject any survivor lacking complete evidence rather than upgrading uncertainty.
- [ ] **Step 4:** Audit cross-file IDs, source URLs, theorem/page locators, BibTeX types, status labels and disposition consistency.
- [ ] **Step 5:** Search for prohibited priority/absence claims, theorem invention, proof attempts, idea selection and stale G06/G07 confidence; correct all findings.
- [ ] **Step 6:** Rewrite `PROJECT_STATE.md` after every other file, naming exactly one next bottleneck and one permitted phase decision.
- [ ] **Step 7:** Run fresh structural validation and manually review decisive evidence rows; automation is a consistency aid, not scientific clearance.

## Self-Review

- **Spec coverage:** Tasks 1–8 cover the formulation dictionary, nine dossiers, G06/G07 special corrections, citation graph, theorem evidence matrix, venue correction, four-way dispositions, ten survival gates and final state order.
- **Placeholder scan:** Every action has a named source class, file and verification target; no deferred-content markers are used.
- **Interface consistency:** Per-gap dossiers feed citation/status ledgers, which feed the aggregate collision audit and revised gap ledger; `PROJECT_STATE.md` consumes only the final aggregate.
- **Phase safety:** The plan contains no candidate theorem, proof step, selected idea or paper-writing task.
