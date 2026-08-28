# Source Version Audit

Audit date: `2026-08-14` (Asia/Shanghai).

## TAME source

- Title: *Optimal use of a black-box learner in semiparametric estimation*.
- Author: Yihong Gu.
- arXiv: `2607.21541v1`, submitted `2026-07-23 17:26:17 UTC`.
- Current arXiv history on the audit date lists only `v1`.
- Official pages:
  - <https://arxiv.org/abs/2607.21541>
  - <https://arxiv.org/html/2607.21541v1>
- Local PDF:
  `literature/plm_4b_form_a0/sources/gu2026_tame_v1.pdf`.
- Local SHA-256:
  `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446`.
- PDF metadata identifies `arXiv:2607.21541v1`; local PDF has 31 physical
  pages and matches the only current public arXiv version by version label,
  title, author, and page content inspected.

## Appendix A.1 source

- Title: *Optimally taming biases in black-box models for efficient semiparametric estimation*.
- Authors: Yihong Gu, Qishuo Yin, Tianxi Cai, Jianqing Fan.
- arXiv: `2606.06368v1`, submitted `2026-06-04 16:36:18 UTC`.
- Current arXiv history on the audit date lists only `v1`.
- Official pages:
  - <https://arxiv.org/abs/2606.06368>
  - <https://arxiv.org/html/2606.06368v1>
- Local PDF:
  `literature/plm_4b_form_a0/sources/gu2026_v1.pdf`.
- Local SHA-256:
  `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD`.
- The duplicate local `gu2026_current.pdf` is byte-identical.

## Proof-package finding

The current TAME table of contents contains Section 5, titled “Proof of
Theorem 2.1,” with Case 1 and Case 2. It does not contain a proof of Theorem
3.1, although the sentence immediately before Theorem 3.1 says that the full
error with explicit `lambda` dependence appears “in the proof.” The visible
Section 5 explicitly says it uses notation only for Theorem 2.1.

The Appendix A.1 source says that proofs are collected in supplemental
materials, but the current arXiv v1 PDF/HTML package inspected here contains
no separate proof of Theorem A.1. This is a source-package limitation, not a
proof that either theorem statement is false.

## Version verdict

`CURRENT PUBLIC SOURCES ARE BOTH v1; NO NEWER ARXIV VERSION EXISTS ON THE AUDIT DATE`.

