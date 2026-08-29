# Manuscript version map

## Current controlling pair

| Role | Source tree | PDF | SHA-256 | Meaning |
|---|---|---|---|---|
| Master-R13 | [`paper/master_r13/`](../paper/master_r13/) | [main.pdf](../paper/master_r13/main.pdf) | `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8` | complete technical master |
| Candidate-C11 | [`paper/iclr2027_candidate_c11/`](../paper/iclr2027_candidate_c11/) | [main.pdf](../paper/iclr2027_candidate_c11/main.pdf) | `A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8` | current anonymous conference candidate; final submission-readiness audit pending |

The roles and hashes are authenticated by [CONTROLLING_ARTIFACTS.tsv](../manifests/CONTROLLING_ARTIFACTS.tsv) and [SHA256SUMS.txt](../manifests/SHA256SUMS.txt). Each controlling artifact has 43 pages. All substantive main text, including the complete Conclusion, ends on page 9; page 10 starts the non-counted Reproducibility Statement, final author-responsibility AI statement, and references. Author review and responsibility are recorded; independent external-human peer review or audit is not claimed.

## Preserved lineage

The archive retains every major manuscript tree rather than deleting superseded versions.

Candidate-C1/Master-R2 preserve one documented source-byte defect that is corrected in Candidate-C1-R1/Master-R3; see the [historical TeX erratum](HISTORICAL_TEX_ERRATUM.md).

| Technical generation | Anonymous/conference generation | Main change represented in public records |
|---|---|---|
| [`master/`](../paper/master/) | — | early technical manuscript baseline |
| [`master_r1/`](../paper/master_r1/) | [`iclr2027/`](../paper/iclr2027/) | early conference-form lineage |
| [`master_r2/`](../paper/master_r2/) | [`iclr2027_candidate_c1/`](../paper/iclr2027_candidate_c1/) | reconstructed earliest preserved Candidate generation in the PLM lineage |
| [`master_r3/`](../paper/master_r3/) | [`iclr2027_candidate_c1_r1/`](../paper/iclr2027_candidate_c1_r1/) | full proof-supplement generation |
| [`master_r4/`](../paper/master_r4/) | [`iclr2027_candidate_c2/`](../paper/iclr2027_candidate_c2/) | registered correctness corrections |
| [`master_r5/`](../paper/master_r5/) | [`iclr2027_candidate_c3/`](../paper/iclr2027_candidate_c3/) | C2 red-team correction integration |
| [`master_r6/`](../paper/master_r6/) | [`iclr2027_candidate_c4/`](../paper/iclr2027_candidate_c4/) | bounded positioning, definition, and reproduction revision |
| [`master_r7/`](../paper/master_r7/) | [`iclr2027_candidate_c5/`](../paper/iclr2027_candidate_c5/) | fixed-space and sequential-M1 core repair |
| [`master_r8/`](../paper/master_r8/) | [`iclr2027_candidate_c6/`](../paper/iclr2027_candidate_c6/) | Level-2 same-public-pair result and source corrections |
| [`master_r8_r1/`](../paper/master_r8_r1/) | [`iclr2027_candidate_c6_r1/`](../paper/iclr2027_candidate_c6_r1/) | bounded microcopy/grammar repair |
| [`master_r9/`](../paper/master_r9/) | [`iclr2027_candidate_c7/`](../paper/iclr2027_candidate_c7/) | selector/empirical-norm repair |
| [`master_r10/`](../paper/master_r10/) | [`iclr2027_candidate_c8/`](../paper/iclr2027_candidate_c8/) | final bounded proof-bookkeeping and contribution-positioning revision |
| [`master_r11/`](../paper/master_r11/) | [`iclr2027_candidate_c9/`](../paper/iclr2027_candidate_c9/) | bounded submission-compliance revision; earlier pre-sign-off lineage |
| [`master_r12/`](../paper/master_r12/) | [`iclr2027_candidate_c10/`](../paper/iclr2027_candidate_c10/) | exact author-sign-off disclosure finalization; immediate historical parent |
| [`master_r13/`](../paper/master_r13/) | [`iclr2027_candidate_c11/`](../paper/iclr2027_candidate_c11/) | bounded ancillary same-pair, definition, and positioning repair; controlling successor |

Use the `paper/*/main.pdf` rows in [PUBLIC_FILE_MANIFEST.tsv](../manifests/PUBLIC_FILE_MANIFEST.tsv) or [SHA256SUMS.txt](../manifests/SHA256SUMS.txt) as the exhaustive index of preserved milestone PDFs. Historical manuscript hashes should not be inferred from names or creation order.

## Source and PDF caveats

The public mirror preserves current PDFs and most first-party manuscript sources, but excludes current Appendix A/B sources and third-party conference style/bibliography payloads. Therefore the presence of `main.tex` does not imply that the controlling paper can be rebuilt from this mirror alone. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

The preserved authorized-diff audit records that Master-R10 and Candidate-C8 scientific sources were identical after derivation and that only `main.tex` plus Appendix B changed relative to their parents. R10/C8 remain immutable historical lineage. The current R13/C11 Appendix A/B sources are excluded from the public mirror, so use the preserved ancillary-revision audit under [`strategy/plm_4b_c11_ancillary_revision_r0/`](../strategy/plm_4b_c11_ancillary_revision_r0/) and the controlling PDFs for the successor record; do not infer a clean public rebuild.

## Anonymity boundary

Candidate-C11 declares `Anonymous Authors`; this archive, by contrast, is a named public record. The archive is not submission, acceptance, novelty, priority, OpenReview, or arXiv evidence.

Do not:

- add this repository URL or public maintainer identity to Candidate-C11;
- edit the Candidate source/PDF to advertise the public archive;
- use a public issue, release note, or file path to connect an active anonymous submission to the named archive;
- treat public release as authorization for submission, upload, or de-anonymization.

Public guide changes belong outside the Candidate tree. The Candidate and Master artifacts should remain hash-verifiable against the controlling manifest.
