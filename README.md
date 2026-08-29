# Four-Budget Minimax Rates for Bounded Partially Linear Models

[中文说明](README.zh-CN.md)

## Research question and result

When a bounded partially linear model (PLM) exposes separate approximation and stochastic budgets for its outcome and propensity nuisance classes, which interactions are information-theoretically necessary for the expected absolute error of the target coefficient?

Within the manuscript's deliberately narrow theorem field, the archive records a four-budget characterization. The primary contribution is matching necessity of the directional `O/P` terms. The two-branch TAME upper architecture and the `q+AB+M` lower structure are inherited; the archive does not present them as new. A secondary result realizes all five component inequalities in one engineered public pair for each fixed sample-size/budget cell: active native hard-law families coexist, while an inactive named splice may reuse the common `q` subfamily. This same-public-pair lift is not needed for the scalar global lower assembly. See the [project overview](docs/PROJECT_OVERVIEW.md), [scientific result map](docs/SCIENTIFIC_RESULT.md), and [controlling manuscript](paper/master_r13/main.pdf).

The main notation is

```text
q = n^(-1/2)        A = a + s^2        B = b + t^2
M = (s ∧ t)^2       O = t(a ∧ t)       P = s(b ∧ s)
X = AB + M + O + P
```

For `0 < v_- < B_0^2`, the controlling theorem bounds the minimax risk above and below by constants, depending on fixed `rho`, times `q+X`. This is not a universal PLM theorem. The field is fixed-infinite-space, fixed-variance, known-pre-data-upper-certificate, sequential-M1, pair-specific, and expected-`L1`. It makes no finite-space matching, heteroskedastic, adaptive, common-rule, computational, confidence-interval, causal, or general-functional claim. Exact statements and boundary strata are indexed in [SCIENTIFIC_RESULT.md](docs/SCIENTIFIC_RESULT.md).

## Controlling artifacts and status

- [Master-R13 PDF](paper/master_r13/main.pdf) is the complete technical master. SHA-256: `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`.
- [Candidate-C11 PDF](paper/iclr2027_candidate_c11/main.pdf) is the current anonymous conference candidate. SHA-256: `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`.
- Formal project progress is **92%**. A **95%** state is only a proposal; it is not adopted and remains contingent on a submission-readiness audit.
- The recorded terminal is `MASTER-R13 AND CANDIDATE-C11 ANCILLARY SAME-PAIR/DEFINITION/POSITIONING REPAIR INTEGRATED AND VERIFIED`.

All substantive main text, including the complete Conclusion, ends on page 9. Page 10 starts non-counted material: the Reproducibility Statement, the final author-responsibility AI statement, and references. This archive is **not peer reviewed, not accepted, and not submission-ready**. Author review and responsibility are recorded; no independent external-human peer review or audit is claimed. The percentage is a project-progress marker, not an acceptance probability or a scientific confidence score. See [PUBLICATION_STATUS.md](PUBLICATION_STATUS.md) and [AI_ASSISTANCE_AND_AUDIT_STATUS.md](docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md).

> **Anonymous-submission boundary:** do not add a link to this named public repository, its maintainer identity, or any other de-anonymizing public locator to Candidate-C11 or an anonymous Candidate submission. Candidate-C11 must remain separate from this public archive.

## Archive snapshot

The versioned [snapshot metadata](manifests/SNAPSHOT_METADATA.json) is the binding source-accounting record. It authenticates the authoritative freeze time, record locator, original record hash/byte count, source file/byte totals, public/exclusion/third-party counts, the complete exclusion-class histogram, a deterministic source-inventory digest, ledger hashes, and both controlling artifacts. The generated [public payload manifest](manifests/PUBLIC_FILE_MANIFEST.tsv), [exclusion ledger](manifests/EXCLUSION_LEDGER.tsv), and [third-party ledger](manifests/THIRD_PARTY_LEDGER.tsv) provide the corresponding row-level evidence. The sensitive authoritative `PROJECT_STATE.md` is not redistributed; its original hash and byte count bind the metadata to its exclusion-ledger row.

These records describe the preserved scientific snapshot payload. Public-facing guides and release-policy files added afterward form a documentation overlay and are not retroactively inserted into the generated payload manifest. Sanitized derivatives retain source/public hashes, source/public byte counts, and explicit transformation labels. The archive is a curated derived mirror, not the authoritative working tree.

## Navigate by goal

| Reader goal | Start here |
|---|---|
| Understand the question, contribution, and limits | [Project overview](docs/PROJECT_OVERVIEW.md) |
| Read the theorem and notation | [Scientific result](docs/SCIENTIFIC_RESULT.md) |
| Locate theorem and proof evidence | [Theorem and proof index](docs/THEOREM_AND_PROOF_INDEX.md) |
| Find a file or subtree | [File map](docs/FILE_MAP.md) |
| Follow decisions, failures, parks, and phases | [Research timeline](docs/RESEARCH_TIMELINE.md) and [decision/phase map](docs/DECISION_AND_PHASE_MAP.md) |
| Compare manuscript generations | [Manuscript version map](docs/MANUSCRIPT_VERSION_MAP.md) |
| Inspect tests, audits, and review evidence | [Validation and audit index](docs/VALIDATION_AND_AUDIT_INDEX.md) |
| Interpret reviewer-style records | [Review-record boundary](review/README.md) |
| Reproduce what the public mirror supports | [Reproducibility guide](docs/REPRODUCIBILITY.md) |
| Understand AI involvement and review limits | [AI assistance and audit status](docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md) |
| Understand archive update policy | [Public release policy](docs/PUBLIC_RELEASE_POLICY.md) |

## Verification and reproducibility

Use [manifests/SHA256SUMS.txt](manifests/SHA256SUMS.txt) to verify every tracked file except the checksum file itself, [snapshot metadata](manifests/SNAPSHOT_METADATA.json) for the binding freeze/accounting record, and [manifests/CONTROLLING_ARTIFACTS.tsv](manifests/CONTROLLING_ARTIFACTS.tsv) for the two controlling PDFs. The analytic theory figure can be regenerated with Python, NumPy, and Matplotlib by following [the figure README](paper/master_r13/figures/README.md). Public archive-policy tests are under [tests/](tests/).

The public mirror does **not** support a clean rebuild or full replay of the current R13/C11 validation suite: current Appendix A/B sources, current validation scripts, conference templates, build intermediates, and third-party full texts are excluded and ledgered. Recorded R10/C8 build, proof-replay, visual, and regression evidence remains preserved under [audit/plm_4b_c7_final_bounded_revision_r0/](audit/plm_4b_c7_final_bounded_revision_r0/) as historical lineage. Tests are corroborating evidence and do not replace analytic proof review or independent external-human verification.

## Rights, review, and release boundaries

The [MIT license](LICENSE) applies only to first-party code under `tools/`, `tests/`, and clearly identified executable scripts. Manuscripts, proofs, notes, decisions, reviews, documentation, figures, and other prose remain all rights reserved; see [CONTENT_RIGHTS.md](CONTENT_RIGHTS.md). No third-party full-text or archive payload is redistributed; see [THIRD_PARTY_NOTICE.md](THIRD_PARTY_NOTICE.md).

Generative AI assisted discovery, literature work, proof drafting and auditing, symbolic checks, figures, and editing. AI-assisted red-team/review evidence is not human peer review or an independent human audit. Model/provider reports should be treated as untrusted review evidence whose claims require verification.

For the archive's inclusion, exclusion, sanitization, immutability, and update rules, read [PUBLIC_RELEASE_POLICY.md](docs/PUBLIC_RELEASE_POLICY.md). This archive is not evidence of submission, acceptance, novelty, priority, an OpenReview action, or an arXiv posting.
