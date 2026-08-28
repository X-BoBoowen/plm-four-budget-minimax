# Phase 0-1 Theoretical ML Frontier Mapping Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Build an auditable, updateable research-intelligence base for a later ICLR-oriented theoretical-ML idea-generation round without selecting an idea or inventing a theorem.

**Architecture:** Markdown ledgers are the single source of truth: the search log records every query and limitation, the source ledger records paper-level identity/content checks, the literature map synthesizes breadth, and the gap ledger records only evidence-backed inferences plus counterevidence. `PROJECT_STATE.md` is updated last from those ledgers so that it contains no conclusions that cannot be traced to them.

**Tech Stack:** Markdown, BibTeX, official/OpenReview/arXiv/proceedings/DOI web sources, local PDF text inspection, PowerShell, bundled Python 3.12 for lightweight validation.

## Global Constraints

- Treat the date as 2026-08-08 and prioritize 2023-2026 work while retaining necessary classics.
- Cover at least 10 substantively different theoretical-ML frontiers and target at least 50 identity-verified primary sources.
- Separate `SOURCE-STATED`, `VERIFIED RESULT`, and `OUR INFERENCE`; search snippets are discovery aids only.
- Every shortlisted gap needs at least two independent supporting sources, one actively sought counter-source/view, 3-6 closest works, collision risk, and an explicit confidence level.
- Do not select a final idea, assert novelty, invent a theorem, begin proofs, or draft paper prose.
- Preserve all user content; never delete, overwrite, reset, or refactor unrelated material.
- Keep the project viable without large-scale GPU computation; CPU toy checks, enumeration, numerical validation, and symbolic computation are allowed.

---

### Task 1: Workspace audit and risk baseline

**Files:**
- Create: `DECISION_LOG.md`
- Create: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: filesystem tree, Git status, installed research tools, network-access observations.
- Produces: dated audit facts and risks referenced by all later files.

- [x] **Step 1: Resolve the absolute workspace and recursively enumerate all existing items, including hidden items.**
- [x] **Step 2: Check Git status, write permissions, bundled Python/PDF tools, LaTeX/R availability, and symbolic/numerical packages.**
- [x] **Step 3: Classify the workspace as empty, partial, or established; record that classification and every preservation/conflict decision.**
- [x] **Step 4: Verify the recorded audit against a fresh directory listing and tool check.**

### Task 2: Minimal research-state system

**Files:**
- Create: `RESEARCH_CHARTER.md`
- Create: `RESEARCH_QUESTION.md`
- Create: `literature/SEARCH_PROTOCOL.md`
- Create: `literature/SEARCH_LOG.md`
- Create: `literature/LITERATURE_MAP.md`
- Create: `literature/GAP_LEDGER.md`
- Create: `literature/SOURCE_LEDGER.md`
- Create: `literature/CLOSEST_WORK.md`
- Create: `literature/references.bib`
- Create: `ideas/IDEA_POOL.md`
- Create: `ideas/KILLED_IDEAS.md`
- Retain: `theory/`, `validation/`, `review/`, `paper/`

**Interfaces:**
- Consumes: Task 1 constraints and the user-specified phase boundary.
- Produces: status semantics, inclusion rules, and templates used by Tasks 3-7.

- [x] **Step 1: Write the charter, research-question scope, kill/pivot rules, and admissibility evidence for the next phase.**
- [x] **Step 2: Write a reproducible search protocol with sources, date/venue coverage, keyword families, inclusion/exclusion rules, duplicate-formulation checks, and failure logging.**
- [x] **Step 3: Initialize substantive ledgers with field definitions and a clear `not yet in Idea Generation` state.**
- [x] **Step 4: Verify that every required path exists and that no empty placeholder file was created.**

### Task 3: Pass 1 breadth search

**Files:**
- Modify: `literature/SEARCH_LOG.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/LITERATURE_MAP.md`
- Modify: `literature/references.bib`

**Interfaces:**
- Consumes: Task 2 protocol and evidence labels.
- Produces: a 10+-frontier map and a pool of 50+ identity-verified primary sources for gap inference.

- [x] **Step 1: Run dated query families for transformer/ICL, reasoning/test-time computation, representation/SSL, feature-learning regimes, optimization/implicit bias, generalization, generative-model theory, robustness/uncertainty, RL/online learning, synthetic-data/model-collapse, alignment/preferences, and multimodal foundations.**
- [x] **Step 2: Verify title, authors, year, status, and a primary URL for each included source using official, OpenReview, arXiv, proceedings, DOI, or publisher records.**
- [x] **Step 3: For every frontier, synthesize motivation, strongest explanations, assumptions, upper/lower/impossibility results, practice gap, conflicting predictions, CPU-only fit, timeliness, and collision risk.**
- [x] **Step 4: Count sources/frontiers and explicitly document shortfalls, inaccessible pages, and unverified candidates.**

### Task 4: Pass 2 gap deep dives and counter-search

**Files:**
- Modify: `literature/GAP_LEDGER.md`
- Modify: `literature/CLOSEST_WORK.md`
- Modify: `literature/SEARCH_LOG.md`
- Modify: `literature/SOURCE_LEDGER.md`

**Interfaces:**
- Consumes: Task 3 frontier evidence.
- Produces: 6-10 adjudication-ready gaps, not candidate ideas.

- [x] **Step 1: Select only gaps for which two independent sources support a precise unresolved boundary, assumption mismatch, theory-practice gap, conflicting prediction, or phase transition.**
- [x] **Step 2: Run a separate counter-query for each gap across alternate terminology and neighboring communities; log works that weaken or kill it.**
- [x] **Step 3: Inspect abstract, introduction, related work, central result, and limitations/future-work sections for each gap-determining paper and record the inspected locations.**
- [x] **Step 4: Complete every mandated gap field, 3-6 closest-work relations, opportunity scores with prose rationale, reviewer objection, confidence, and remaining search.**

### Task 5: Reference identity and field-level verification

**Files:**
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`
- Modify: `literature/SEARCH_LOG.md`

**Interfaces:**
- Consumes: all sources cited in Tasks 3-4.
- Produces: a BibTeX set containing only identity-verified records and a transparent verification-status summary.

- [x] **Step 1: Cross-check authors/title/year/venue/status/identifier for all core sources against at least two metadata or primary-content endpoints when available.**
- [x] **Step 2: Grade discrepancies as critical, warning, or informational; exclude unverifiable records from core evidence and BibTeX.**
- [x] **Step 3: Check BibTeX keys, identifiers, URLs, duplicated titles, author ordering, and year/status consistency.**
- [x] **Step 4: Record verified/check-suggested/needs-fix/unverifiable totals and unresolved metadata conflicts.**

### Task 6: Negative findings and project-state handoff

**Files:**
- Modify: `ideas/KILLED_IDEAS.md`
- Modify: `literature/GAP_LEDGER.md`
- Modify: `DECISION_LOG.md`
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: verified findings and killed/deprioritized gaps from Tasks 3-5.
- Produces: a single-context handoff for the next research round.

- [x] **Step 1: Record directions covered by prior work, likely incremental-only, low-ICLR relevance, or incompatible with the compute constraint without pretending that a formal idea was killed.**
- [x] **Step 2: Identify exactly one next bottleneck that currently limits the research ceiling and explain why.**
- [x] **Step 3: Update every mandatory `PROJECT_STATE.md` field from the final ledgers and list every created/updated file.**
- [x] **Step 4: Confirm that confirmed findings contain no unverified hypotheses and that no idea selection or theorem invention occurred.**

### Task 7: Final adversarial consistency audit

**Files:**
- Modify as needed: all project Markdown and BibTeX files.

**Interfaces:**
- Consumes: complete Tasks 1-6 output.
- Produces: internally consistent, PI-ready Phase 0/1 research memory.

- [x] **Step 1: Check cross-file IDs, citation keys, source counts, dates, confidence labels, and project-phase wording.**
- [x] **Step 2: For every high-priority gap, verify supporting evidence, counterevidence, nearest work, 2025-2026 coverage, collision risk, and compute feasibility.**
- [x] **Step 3: Search for prohibited novelty claims, unsupported absence claims, placeholders, and accidental theorem/idea selection; correct every occurrence.**
- [x] **Step 4: Re-run the directory and BibTeX audits, then mark the plan checkboxes and update `PROJECT_STATE.md` one final time.**

## Self-Review

- Spec coverage: Tasks 1-7 cover workspace audit, state management, reproducible breadth/depth search, evidence labeling, counter-search, reference verification, gap scoring, negative findings, final state, and adversarial QA.
- Placeholder scan: the plan contains no deferred content markers; every action has an explicit deliverable or verification target.
- Interface consistency: `SEARCH_PROTOCOL.md` defines rules; `SEARCH_LOG.md` records execution; `SOURCE_LEDGER.md` and `references.bib` hold source-level evidence; `LITERATURE_MAP.md` synthesizes frontiers; `GAP_LEDGER.md` and `CLOSEST_WORK.md` adjudicate gaps; `PROJECT_STATE.md` summarizes them last.

