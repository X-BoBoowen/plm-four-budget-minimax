# File map

## How to read the tree

This repository has two layers:

1. the generated scientific snapshot payload indexed by [PUBLIC_FILE_MANIFEST.tsv](../manifests/PUBLIC_FILE_MANIFEST.tsv); and
2. public-facing documentation, release machinery, manifests, and tests added around that payload.

The payload manifest is exhaustive for the source snapshot bound by [SNAPSHOT_METADATA.json](../manifests/SNAPSHOT_METADATA.json), not for later guide files. Do not use a live recursive file count as a substitute for the authenticated snapshot accounting.

## Top-level map

| Area | Purpose and authority notes |
|---|---|
| `README.md`, `README.zh-CN.md` | English and Chinese public entry points. |
| `PUBLICATION_STATUS.md` | Current public status boundary; use it instead of inferring current state from historical ledgers. |
| `LICENSE`, `CONTENT_RIGHTS.md`, `THIRD_PARTY_NOTICE.md` | Code license scope, reserved-content rights, and third-party handling. |
| `RESEARCH_CHARTER.md` | Early mission, gates, and kill/pivot policy; historical context, not the current theorem statement. |
| `RESEARCH_QUESTION.md` | Evolution from mission-level mapping to the PLM question; later sections supersede the early “no direction selected” header. |
| `LESSONS_FROM_G07.md` | Failure-informed admission rules derived from a parked program. |
| `CLAIM_LEDGER.md` | Large historical claim ledger containing superseded percentages and artifacts. For current authority use the controlling manifest, Master-R13, current audits, and `PUBLICATION_STATUS.md`. |
| `.gitattributes`, `.gitignore` | Repository byte-preservation and ignore rules. |
| `audit/` | Recorded proof, build, visual, source, package, and reproduction audits. Audit prose records what was checked; it is not itself a proof. |
| `docs/` | Public guides plus preserved design/implementation records. |
| `ideas/` | Idea tournament, ranking, killed, failed-at-generation, and parked records. |
| `literature/` | First-party literature maps, theorem-level comparisons, bibliographic metadata, and audit notes. Third-party full texts are excluded. |
| `manifests/` | Binding snapshot metadata plus public payload, exclusion, third-party, checksum, and controlling-artifact indexes. These are the archive-accounting authority. |
| `paper/` | Architecture records, historical manuscript generations, figures, current Master-R13, and anonymous Candidate-C11. |
| `programs/` | Broader frontier and synthesis program records, including negative and null outcomes. |
| `review/` | Internal and AI-assisted red-team/reviewer-style evidence. Read its [directory boundary](../review/README.md); it does not establish independent human review. |
| `strategy/` | Frozen protocols, authority boundaries, decisions, terminals, credit rules, and phase transitions. |
| `tests/` | MIT-licensed archive-policy/exporter regression tests. These test release mechanics, not the PLM theorem. |
| `theory/` | Mathematical formulation, construction, proof, falsifier, and audit work, including the PLM component chain. |
| `tools/` | MIT-licensed public-snapshot policy and exporter. |
| `validation/` | Executable checks, exact-identity tests, outputs, and ledgers. Some current validation sources are excluded and only their audit records remain. |

## High-value subtrees

| Subtree | Reader use |
|---|---|
| [`paper/master_r13/`](../paper/master_r13/) | Controlling technical manuscript, PDF, source files that are public, claim/assumption/citation/proof indexes, and analytic figure assets. |
| [`paper/iclr2027_candidate_c11/`](../paper/iclr2027_candidate_c11/) | Current anonymous Candidate. Do not add public-repository links or identity markers. |
| [`paper/master_r12/`](../paper/master_r12/), [`paper/iclr2027_candidate_c10/`](../paper/iclr2027_candidate_c10/) | Immediate historical parent containing the author-sign-off disclosure finalization. |
| [`paper/master_r11/`](../paper/master_r11/), [`paper/iclr2027_candidate_c9/`](../paper/iclr2027_candidate_c9/) | Earlier preserved pre-sign-off submission-compliance lineage. |
| [`paper/master_r10/`](../paper/master_r10/), [`paper/iclr2027_candidate_c8/`](../paper/iclr2027_candidate_c8/) | Earlier preserved proof-bookkeeping/positioning lineage. |
| [`paper/architecture/`](../paper/architecture/) | Claim hierarchy, terminology, evidence budget, proof placement, and manuscript architecture. |
| `paper/master*`, `paper/iclr2027_candidate*` | Preserved historical manuscript generations; use [MANUSCRIPT_VERSION_MAP.md](MANUSCRIPT_VERSION_MAP.md) and the [historical TeX erratum](HISTORICAL_TEX_ERRATUM.md). |
| [`theory/plm_4b_char_k2/`](../theory/plm_4b_char_k2/) | Early matching four-budget characterization package. |
| [`theory/plm_4b_q1_proof_closure_r1/`](../theory/plm_4b_q1_proof_closure_r1/) | Q1 upper/lower closure and obligation records. |
| [`theory/plm_4b_single_pair_k0/`](../theory/plm_4b_single_pair_k0/) | Common-pair construction and membership/assembly audits. |
| [`strategy/plm_4b_c7_final_bounded_revision_r0/`](../strategy/plm_4b_c7_final_bounded_revision_r0/) | Final bounded-revision protocol, claim boundaries, authorized diff, and AI-return intake. |
| [`audit/plm_4b_c7_final_bounded_revision_r0/`](../audit/plm_4b_c7_final_bounded_revision_r0/) | Current public proof replay, build/visual, positioning, authorized-diff, test, and proof-event records. |
| [`validation/plm_4b_common_stochastic_k10/`](../validation/plm_4b_common_stochastic_k10/) | Public exact-identity/falsifier tests for the common-stochastic lower component. |
| [`audit/reproduction/`](../audit/reproduction/) | Older frozen reproduction workflow and run records; it targets Candidate-C1-R1/Master-R3, not R13/C11. |
| [`review/`](../review/) | Red-team reports and reviewer simulations; check each report's credit boundary. |
| [`literature/audits/`](../literature/audits/) | Theorem-level literature audit trail and negative-search records. |

## Manifest-guided exhaustive lookup

To locate a specific archived payload, search the `public_path` column of [PUBLIC_FILE_MANIFEST.tsv](../manifests/PUBLIC_FILE_MANIFEST.tsv). Each row records:

- the public and source-relative paths;
- source and public SHA-256 values;
- source and public byte counts;
- publication class; and
- any sanitization transformation.

To understand an omission, search [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv). For third-party material, also inspect [THIRD_PARTY_LEDGER.tsv](../manifests/THIRD_PARTY_LEDGER.tsv). Sensitive rows may use opaque locators; the archive intentionally does not reveal the excluded content or private source location.

## Current proof-source caveat

Master-R13's [main source](../paper/master_r13/main.tex) inputs Appendix A and Appendix B, but those two current sources are not present in the public mirror. Their exclusion is recorded in the exclusion ledger. Use the [controlling PDF](../paper/master_r13/main.pdf), [proof location index](../paper/master_r13/PROOF_LOCATION_INDEX.md), and preserved R10/C8 [proof replay audit](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_REPLAY_AUDIT.md). Do not infer that a public source link exists merely because the TeX input command appears in `main.tex`, and do not claim a clean R13/C11 rebuild from this mirror.
