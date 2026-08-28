# Allowed change manifest

Status: `FROZEN BEFORE MANUSCRIPT EDITING`  
Freeze time: `2026-08-26T13:21:06.5100365+08:00`

## Authorized manuscript changes

| ID | Master-R6 file(s) | Exact allowed change | A0 issue |
|---|---|---|---|
| C4-01 | `appendices/C_q_p_lower.tex`, `D_o_lower.tex`, `E_ab_lower.tex`, `F_m_lower.tex` | Define one uniform finite-group Walsh convention in C and make D--F cite it; no amplitude, Gram, TV, rate, or theorem change. | A0-I01 |
| C4-02 | `main.tex` | Replace ambiguous strict-interior prose by `lower-endpoint slack` or `strict lower-endpoint slack stratum`, defined as `v_-<B_0^2`; retain theorem symbols E/I/S. | A0-I10 |
| C4-03 | `main.tex` | Front-load constant conditional variance, known budgets, represented classes, pair-specific rule, and different-pair maximum-to-sum lower quantifiers while preserving the O/P ray story. | A0-I05--I09 |
| C4-04 | `main.tex` | Explain budgets as declared upper certificates supplied by approximation and finite-class/parametric/localized-complexity analyses; disclaim data-adaptive budget estimation. | A0-I06 |
| C4-05 | `main.tex` | State at the first lower assembly that component pairs may differ, the outer scalar dominates each pair, and only a deterministic maximum-to-sum inequality is used; remove duplicate prose. | A0-I07--I09 |
| C4-06 | `main.tex` | Add compact theorem-level Jin B.1, Jin--Syrgkanis 7.5, Gu A.1, and TAME 3.2/(3.7) field comparison without priority language. | A0-I03 |
| C4-07 | `main.tex` | State the exact COLT version closed and the broader unresolved fields. | A0-I04 |
| C4-08 | `main.tex` | Compress only repeated limitation/dependency prose to pay for C4-03/04/06/07; key limitations remain in the main text. | A0-I03--I09 |
| C4-09 | `figures/README.md`, QA/audit records | Preserve the generator, add minimal portable execution instructions, and rerun it in isolation; no analytic formula, data, or figure change. | A0-I02 |

## Authorized non-manuscript records

- `paper/master_r6/MASTER_R6_QA.md` and `paper/iclr2027_candidate_c4/CANDIDATE_C4_QA.md`.
- Master/Candidate `MANUSCRIPT_CLAIM_LEDGER.md`, `CITATION_LOCATION_INDEX.md`, and `PROOF_LOCATION_INDEX.md` only where locators/approved boundary wording must reflect C4.
- `strategy/plm_4b_p1_c4_revision_r0/*`, the three specified internal review files, root `CLAIM_LEDGER.md`, `DECISION_LOG.md`, and `PROJECT_STATE.md`.
- A deterministic validation/audit helper and generated render/manifests under `validation/plm_4b_p1_c4_revision_r0/`.

## Prohibited diffs

No edit to `macros.tex`, bibliography entries, ICLR style/BST files, figure analytic data, figure source formulas, Appendices A/B/G--K, theorem statements, equations defining `q,AB,M,O,P`, upper/lower constants, hard-family amplitudes, likelihood/Gram/TV calculations, model quantifier order, or scientific assumptions. Candidate-C4 may not contain any scientific source diff from verified Master-R6.

## Protected sources

`paper/master_r5/`, `paper/iclr2027_candidate_c3/`, A0 M/S/G returns, H2 packages, historical proof/validation assets, and `literature/references.bib` are read-only. All hashes are checked before and after execution.

