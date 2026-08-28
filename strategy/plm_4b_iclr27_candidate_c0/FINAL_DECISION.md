# PLM-4B-ICLR27-CANDIDATE-C0 Final Decision

Decision time: `2026-08-23T13:44:51.1339904+08:00`.

## Authority and protocol integrity

All Master-R1 authority hashes and the 51-file immutable input manifest
matched before observation or candidate creation.  The six protocol files
were frozen at `2026-08-23T13:28:07.2017173+08:00`; their hashes still match
the D-0217 record.  No amendment was made.

## Official-rule and page-boundary verdict

The official ICLR 2027 author rules require at most nine pages of initial
main text, exclude references, allow appendices after the bibliography, and
exclude the AI-use and reproducibility statements.  Master-R1 and Candidate-C0
both end numbered main text with the final Conclusion line on page 9.  Page 10
begins the excluded statements and references; Appendix A begins after the
bibliography on page 11.

`NO SCIENTIFIC DISTILLATION REQUIRED — COUNTED MAIN TEXT IS ALREADY WITHIN NINE PAGES`.

## Candidate construction and no-drift verdict

Candidate-C0 was derived in `paper/iclr2027/` using the freshly downloaded
official ICLR 2027 style/BST.  Every section, appendix, figure/data/source,
table, macro, and bibliography file is byte-identical to Master-R1.  The
complete `main.tex` diff is the single addition
`\hypersetup{hidelinks}`.  The frozen 14 theorem-like, 9 proof, and 97
displayed-mathematics objects remain identical.  Title, abstract, claim
hierarchy, known-budget limitation, M1 restriction, non-polynomial-time
limitation, and TAME attribution are preserved.

Candidate key hashes:

- `main.tex`: `40406980C3D0480C31658D8FBBCA3FA3BF69C287840582B5969439E64F399388`;
- `main.pdf`: `CB05F630FA87FDC57DE31DE886AECB4D5C1A9EAF0A797D300C2608A374C5367D`;
- `references.bib`: `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37`.

## Build, visual, annotation, and anonymity gates

- Build exit code 0; zero LaTeX errors, undefined citations/references,
  duplicate labels, or overfull boxes.
- 21 US-Letter pages; no encryption.
- All 21 pages rendered and visually inspected; no clipping, overlap, missing
  glyph, black block, unreadable formula, or colored hyperlink frame.
- Figure 1 and both tables are clear; no source or font reduction was made.
- 234 link annotations retain actions/destinations; zero have a positive
  `/Border` or `/BS /W` width.
- Anonymous Authors and review mode are active; `\iclrfinalcopy` is inactive.
- PDF metadata contains no author, title, subject, keywords, username,
  institution, or local path.

## Current-version and desk gates

The exact pre-terminal version gate found no change in arXiv `2606.06368`
(v1), `2607.21541` (v1), `2512.17341` (v2), `2507.02275` (v3), or OpenReview
`hE0fklpjVk` (last modified 2 May 2026).  The frozen theorem-level audit
therefore remains controlling; no broad novelty search or firstness claim was
made.  All document-level desk-reject gates pass.  OpenReview profiles,
author freeze/order, quotas, reciprocal reviewing, declarations, and upload
remain explicit human actions and were not executed.

## Single terminal

`ICLR 2027 SUBMISSION CANDIDATE C0 BUILT — NINE-PAGE MAIN TEXT CONFIRMED, NO SCIENTIFIC COMPRESSION REQUIRED, VISIBLE LINK FRAMES REMOVED, NO SCIENTIFIC DRIFT`

## Progress and boundary

`85% — ICLR-COMPLIANT SUBMISSION CANDIDATE BUILT; FULL MOCK REVIEW PENDING`.

This phase authorizes no scientific mock review, rebuttal, new proof,
experiment, deanonymization, OpenReview account action, submission, or upload.
The only next PI decision is whether to authorize one separately frozen full
scientific mock-review phase on the immutable Candidate-C0 artifact.
