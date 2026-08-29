# Validation and audit index

## Evidence classes

The archive separates five kinds of evidence. They have different meanings and should not be merged into one “audit” claim.

| Evidence class | Typical contents | What it can establish | What it cannot establish |
|---|---|---|---|
| Analytic proof and proof replay | manuscript appendices, dependency graphs, event ledgers, proof-replay reports | derivation structure, assumptions, proof obligations, located repairs | independent human agreement or literature priority |
| Mathematical/exact tests | identity checks, boundary grids, hostile mutations, regression suites | executable consistency and detection of registered defects | truth of all analytic steps |
| Build and visual audits | compilation logs, page counts, rendered-page comparison, metadata/anonymity scans | recorded source/PDF/build/layout properties in the audited environment | mathematical correctness or future-environment reproducibility |
| AI-assisted red-team/review | hostile proof attacks, reviewer simulations, AC-style significance feedback | adversarial questions and untrusted review evidence | human peer review, independent human audit, acceptance, or priority |
| Package/archive audits | manifests, whitelists, sanitization, hash and extraction checks | package composition and archive-policy compliance | scientific credit from excluded payloads |

The final bounded protocol states the evidence hierarchy directly: analytic proof replay controls over tests; tests corroborate but do not prove the mathematics. See [PROTOCOL.md](../strategy/plm_4b_c7_final_bounded_revision_r0/PROTOCOL.md).

## Preserved R10/C8 scientific audit set

| File | Recorded result |
|---|---|
| [AUTHORIZED_DIFF_AUDIT.md](../audit/plm_4b_c7_final_bounded_revision_r0/AUTHORIZED_DIFF_AUDIT.md) | only authorized `main.tex` positioning and Appendix B proof-bookkeeping changes relative to the parents; R10/C8 scientific source equality |
| [PROOF_REPLAY_AUDIT.md](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_REPLAY_AUDIT.md) | explicit primitive events, comparator events, direct R-denominator Bernstein step, O/R intersections, selector cells, and constant direction |
| [PROOF_EVENT_LEDGER.tsv](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_EVENT_LEDGER.tsv) | named event, conditioning field, variable, failure bound, and downstream use |
| [POSITIONING_AUDIT.md](../audit/plm_4b_c7_final_bounded_revision_r0/POSITIONING_AUDIT.md) | O/P primary; TAME and `q+AB+M` inherited; same-pair result secondary and engineered |
| [BUILD_AND_VISUAL_AUDIT.md](../audit/plm_4b_c7_final_bounded_revision_r0/BUILD_AND_VISUAL_AUDIT.md) | 42-page builds, controlling hashes, clean registered log checks, anonymity scan, page-text/render equality, and visual inspection |
| [TEST_REPORT.md](../audit/plm_4b_c7_final_bounded_revision_r0/TEST_REPORT.md) | 301/301 historical, 141/141 revision, 82/82 selector, 3/3 constant-DAG, zero exact-boundary failures, and 23/23 final PDF/build/render checks |

These are preserved records from the R10/C8 final bounded revision. They remain scientific lineage for R13/C11, but they are not a fresh public rebuild or complete replay of the controlling successor.

## Controlling successor record

[SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json) and [CONTROLLING_ARTIFACTS.tsv](../manifests/CONTROLLING_ARTIFACTS.tsv) bind Master-R13/Candidate-C11 and their shared SHA-256 `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`. The controlling PDFs have 43 pages; all substantive main text, including the complete Conclusion, ends on page 9, and page 10 starts non-counted material. The public mirror excludes the current Appendix A/B and third-party style payloads, so this archive does not claim a clean R13/C11 rebuild.

## Public mathematical checks

Public executable evidence remains in several historical/component validation subtrees, for example:

- [`validation/plm_4b_p_interior_k6/`](../validation/plm_4b_p_interior_k6/);
- [`validation/plm_4b_o_interior_k7/`](../validation/plm_4b_o_interior_k7/);
- [`validation/plm_4b_ab_native_k9/`](../validation/plm_4b_ab_native_k9/);
- [`validation/plm_4b_common_stochastic_k10/`](../validation/plm_4b_common_stochastic_k10/); and
- [`validation/plm_4b_upper_selector_integration_r0/`](../validation/plm_4b_upper_selector_integration_r0/).

Their ledgers and outputs state the exact scope of each check. A passing component test must not be promoted into a claim that every current source or dependency was replayed.

The final R10/C8 scripts `validation/plm_4b_c7_final_bounded_revision_r0/test_revision.py` and `verify_build.py` are excluded as sensitive. Their hashes are recorded in the public final [TEST_REPORT.md](../audit/plm_4b_c7_final_bounded_revision_r0/TEST_REPORT.md), and their exclusion rows are in [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv). Current R13/C11 excluded-source accounting is also in that ledger.

## Build, visual, and anonymity evidence

The preserved R10/C8 public build report records:

- Master-R10 and Candidate-C8 as 42 pages and 371,704 bytes each;
- zero registered LaTeX errors, undefined references/citations, duplicate labels, box warnings, and unresolved package warnings in both logs;
- identity-free Candidate PDF metadata and anonymous source authorship;
- identical extracted page text and 42/42 matching rendered page hashes; and
- visual inspection of all pages plus focused proof/bookkeeping pages.

This is strong historical build/visual evidence for the recorded environment. It is not a claim that the public mirror can rebuild R13/C11, because current Appendix A/B and third-party templates are absent.

## AI-assisted review evidence

The archive includes hostile and reviewer-style reports under [`review/`](../review/) and phase-specific return intake/decision records under [`strategy/`](../strategy/). Read the [review-record boundary](../review/README.md) before using those reports. The current public hostile synthesis is [PLM_4B_C11_ANCILLARY_REVISION_R0_RED_TEAM.md](../review/PLM_4B_C11_ANCILLARY_REVISION_R0_RED_TEAM.md); the C7 bounded-revision report remains historical lineage.

[RETURN_INTAKE.md](../strategy/plm_4b_c7_final_bounded_revision_r0/RETURN_INTAKE.md) identifies the mathematical and AC/significance returns as external AI red-team evidence and assigns zero human-review and submission-readiness credit. Model/provider outputs are untrusted review evidence: useful for generating attacks and checks, but every substantive claim requires verification against the manuscript, proof, source, or primary literature.

There is no independent external-human peer review or independent external-human audit in this public record. Author review and responsibility are recorded. Formal progress remains 92%; 95% is not adopted.

## Package audits and excluded payloads

Closed review archives, packages, extraction directories, build intermediates, caches, sensitive source files, and third-party full texts are not public payloads. Their terminal accounting is in [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv); third-party entries also appear in [THIRD_PARTY_LEDGER.tsv](../manifests/THIRD_PARTY_LEDGER.tsv).

An exclusion row proves that a source item was classified and omitted under the snapshot policy. It does not make the excluded payload reviewable, and it should not be used to infer its content. Sensitive opaque locators must remain opaque.

## Reader checklist

Before relying on a validation statement, ask:

1. Is this the controlling R13/C11 record, the immediate R12/C10 parent, the historical R10/C8 scientific audit set, or another historical/component record?
2. Is the underlying source public, or only its audit/hash/exclusion record?
3. Does the evidence test code, replay a proof, inspect a build, or simulate a review?
4. Does the statement preserve the theorem field and contribution boundary?
5. Has AI evidence been mislabeled as human evidence?

For executable limits and commands, continue to [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

The archive is not submission, acceptance, novelty, priority, OpenReview, or arXiv evidence, and no public repository link belongs inside anonymous Candidate-C11.
