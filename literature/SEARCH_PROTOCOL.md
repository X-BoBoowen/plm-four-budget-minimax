# Search Protocol

Protocol version: 1.0  
Date fixed for this round: 2026-08-08

## Purpose and unit of evidence

The protocol supports two passes: a breadth map over substantively different theoretical-ML frontiers, then adversarial deep dives on 6-10 precise gaps. The paper—not a search result—is the evidence unit. Search pages, snippets, blogs, and surveys may discover sources but cannot establish a theorem, limitation, or unresolved gap.

## Data sources and precedence

1. OpenReview forum and official ICLR pages.
2. arXiv abstract/version pages and PDFs.
3. Official proceedings for NeurIPS, ICML/PMLR, COLT/PMLR, AISTATS/PMLR, ALT/PMLR, and JMLR.
4. DOI/Crossref and publisher pages for identity/status cross-checks.
5. Author pages only as supplementary evidence.
6. Semantic Scholar, Google Scholar, OpenAlex, and general web search only for discovery or an additional metadata cross-check.

If a formal venue and arXiv version coexist, record both and distinguish the publication year/status from the preprint version date.

## Time and venue coverage

- Primary emphasis: 2023-08-01 through 2026-08-08, including recent preprints and OpenReview submissions whose status is explicitly recorded.
- Backward search: foundational or best-known works needed to define assumptions, bounds, mechanisms, or impossibility results.
- Venue emphasis: ICLR, NeurIPS, ICML, COLT, AISTATS, ALT, JMLR; adjacent theory/statistics/economics/control venues are included when they contain the operative result.

## Frontier and keyword families

Each family is combined with variants of `theory`, `theoretical`, `characterization`, `lower bound`, `impossibility`, `necessary`, `phase transition`, `generalization`, `sample complexity`, and `limitations`.

1. **Transformer / attention / ICL:** in-context learning, induction heads, transformer expressivity, algorithm simulation, attention limitations, length generalization.
2. **Reasoning / test-time computation:** chain of thought, test-time scaling, verifier, search, self-consistency, reasoning length, compute allocation.
3. **Representation / SSL / contrastive:** identifiability, invariance, transfer, augmentation, collapse, nonlinear ICA, contrastive risk.
4. **Feature learning regimes:** neural tangent kernel, mean field, lazy training, finite width, rich regime, representation/feature learning.
5. **Optimization dynamics:** implicit bias, grokking, edge of stability, nonconvex dynamics, sharpness, gradient descent.
6. **Generalization:** stability, PAC-Bayes, compression, data-dependent complexity, interpolation, benign overfitting, deep networks.
7. **Generative models:** diffusion, score matching, flow matching, discrete diffusion, energy based, sampling error, memorization.
8. **Robustness / uncertainty:** distribution shift, OOD, calibration, selective prediction, conformal prediction, abstention, robustness.
9. **RL / online / games:** offline RL, coverage, partial coverage, pessimism, online learning, multi-agent learning, equilibrium.
10. **Synthetic data / self-training:** model collapse, recursive training, self-consuming loops, pseudo-labeling, data curation, curriculum.
11. **Alignment / preferences:** RLHF, DPO, preference learning, reward modeling, misspecification, identifiability, overoptimization.
12. **Multimodal foundations:** multimodal contrastive learning, shared representation, modality gap, identifiability, alignment, missing modalities.

## Inclusion criteria

- Primary research with a theoretical result, formal model, lower/upper bound, impossibility statement, characterization, or mechanism directly relevant to the frontier.
- Identity can be verified on at least one primary endpoint and preferably a second metadata endpoint.
- The work materially informs the frontier's strongest explanation, assumptions, boundary, conflict, or collision risk.
- Surveys are included only as navigational sources and are not counted as primary-source evidence.

## Exclusion criteria

- Search snippets, news, blogs, social posts, lecture notes, or uncitable repositories as final evidence.
- Empirical-only work unless needed to define a central phenomenon; such works are labeled context and excluded from the primary-theory count.
- Duplicated arXiv/venue versions counted as separate papers.
- Sources with unverifiable identity or inaccessible evidence used as a core gap premise.
- Superficial keyword matches with no operative relation to the theoretical question.

## Identity verification

For each included paper record title, ordered authors, year, venue/status, and at least one arXiv/DOI/OpenReview/official-proceedings URL. Prefer a two-source cross-check (for example official proceedings plus arXiv, or OpenReview plus arXiv). Metadata conflicts are graded:

- **Critical:** wrong core title, author/order, or identifier pointing to another work—must fix or exclude.
- **Warning:** online/publication year, venue status, issue, or minor pagination differs—record and adjudicate.
- **Information:** capitalization, initials, abbreviation, or punctuation differs—normalize without changing identity.

## Content verification for gap-determining works

At minimum inspect the abstract, introduction, related-work discussion, main theorem/core conclusion, and limitation/future-work material. Record actual sections/pages or HTML headings in `SOURCE_LEDGER.md`. A gap claim must cite what the source establishes and distinguish:

- `SOURCE-STATED`: the authors explicitly identify a limitation or open question.
- `VERIFIED RESULT`: a theorem, proposition, or documented experiment directly supports the statement.
- `OUR INFERENCE`: synthesis across sources; never phrased as an established absence.

## Gap test

A gap is admissible only if it is precise enough to be false, supported by at least two independent sources, challenged by an active counter-search, compared to 3-6 closest works, and classified as a missing boundary/characterization, assumption gap, theory-practice gap, conflicting prediction, unexplained phase transition, or justified other type. “Not found” is logged as search coverage, not converted into “does not exist.”

## Formulation-duplicate and collision search

For each gap:

1. Extract its mathematical object, feedback model, loss, distribution assumptions, and desired conclusion.
2. Search synonyms plus theorem-language variants (`necessary`, `minimax`, `identifiability`, `hardness`, `separation`, `equivalence`).
3. Search neighboring communities (statistics, optimization, information theory, control, economics/game theory, causal representation learning).
4. Follow backward references and forward citations from the closest work when accessible.
5. Record any formulation translation and whether it closes, weakens, or leaves the gap.

## Search execution and failure logging

Every query family receives a dated entry in `SEARCH_LOG.md` with source, exact query or navigation path, result disposition, and limitations. Record rate limits, paywalls, robots denial, inaccessible PDFs, missing versions, and metadata conflicts. Search failures must not be silently retried through a less reliable source and then treated as success.

## Source-status vocabulary

- **Peer reviewed / proceedings:** official venue page or proceedings record verified.
- **OpenReview:** forum/status recorded exactly; acceptance is claimed only when shown by the venue record.
- **arXiv preprint:** versioned preprint; no inferred acceptance.
- **Survey/review:** navigational, not primary evidence.
- **Non-academic/context:** discovery or phenomenon context only.
- **UNVERIFIED:** identity or operative content could not be checked; excluded from core evidence and `references.bib`.

## Stopping and refresh rules

Breadth stops after at least 10 distinct frontiers and at least 50 identity-verified primary sources, provided each frontier has enough evidence to state its leading explanation and major risks. Gap depth stops only after each shortlisted gap has counterevidence and closest-work coverage. Because 2025-2026 status can change, all preprints and OpenReview records should be refreshed immediately before Idea Generation.
