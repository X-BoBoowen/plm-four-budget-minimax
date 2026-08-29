# Theorem and proof index

This index points only to files present in the public archive. The [controlling PDF](../paper/master_r12/main.pdf) contains the complete manuscript. Current Appendix A/B source files are excluded; the table therefore links the PDF, public location indexes, and preserved audit records for those portions.

## Headline statements

| Claim | Exact public location |
|---|---|
| Model, public classes, four budgets, M1/Q1 information order | [Master-R12 `main.tex`](../paper/master_r12/main.tex), “Experiment and native quantifiers”; [ASSUMPTION_LEDGER.md](../paper/master_r12/ASSUMPTION_LEDGER.md); PDF Appendix A |
| Rate notation `q,A,B,M,O,P,X` | [Master-R12 `main.tex`](../paper/master_r12/main.tex), equation `eq:terms` |
| Three-stratum E/I/S theorem | [Master-R12 `main.tex`](../paper/master_r12/main.tex), Theorem 1 / `thm:main`; [main.pdf](../paper/master_r12/main.pdf) |
| Pair-specific global upper | [Master-R12 `main.tex`](../paper/master_r12/main.tex), Proposition 2 / `prop:upper`; PDF Appendix B, equations (B.1)–(B.33) |
| Level-2 same-public-pair lower | [Master-R12 `main.tex`](../paper/master_r12/main.tex), Proposition 3 / `prop:same-pair-lower`; [Appendix L](../paper/master_r12/appendices/L_same_pair_lower.tex) |

## Proof components

| Component | Exact proof / evidence location | Scope note |
|---|---|---|
| Sequential M1 transfer and model quantifiers | [PROOF_LOCATION_INDEX.md](../paper/master_r12/PROOF_LOCATION_INDEX.md), [Appendix K index](../paper/master_r12/appendices/K_proof_location_index.tex), and PDF Appendix A/B | current A/B source excluded from public mirror |
| Complete upper proof | [controlling PDF](../paper/master_r12/main.pdf#page=12), Appendix B (B.1)–(B.33); preserved R10/C8 [proof replay audit](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_REPLAY_AUDIT.md); [proof-event ledger](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_EVENT_LEDGER.tsv) | TAME architecture inherited; historical public audit records the event-bookkeeping repair |
| `q` lower and `P=s(b\wedge s)` lower | [Appendix C](../paper/master_r12/appendices/C_q_p_lower.tex), (C.1)–(C.21) | target-capped scalar and propensity-direction witnesses |
| `O=t(a\wedge t)` lower | [Appendix D](../paper/master_r12/appendices/D_o_lower.tex), (D.1)–(D.15) | outcome-direction witness |
| `ab` lower | [Appendix E](../paper/master_r12/appendices/E_ab_lower.tex), (E.1)–(E.13) | inherited product component |
| `M=(s\wedge t)^2` lower | [Appendix F](../paper/master_r12/appendices/F_m_lower.tex), (F.1)–(F.15) | inherited common-stochastic component |
| Component assembly and constants | [Appendix G](../paper/master_r12/appendices/G_lower_assembly_constants.tex), (G.1)–(G.3) | maximum-to-sum, not addition of unrelated Bayes risks |
| Same-public-pair lift | [Appendix L](../paper/master_r12/appendices/L_same_pair_lower.tex) | engineered, cell-dependent, secondary strengthening |
| Empty and saturation boundaries | [Appendix H](../paper/master_r12/appendices/H_boundary.tex), (H.1)–(H.6) | saturation lower is an outer singleton-pair witness, not pairwise |
| Measurability and nonclaims | [Appendix I](../paper/master_r12/appendices/I_assumptions_measurability.tex) | no computational/adaptive claim |
| End-to-end proof audit | [Appendix J](../paper/master_r12/appendices/J_proof_audit.tex) | internal analytic audit, not human peer review |
| In-manuscript proof dependency graph | [Appendix K](../paper/master_r12/appendices/K_proof_location_index.tex) | says no project-internal historical terminal is a proof dependency |

## Directional lower logic

The `P` witness flips a propensity sign and compensates the outcome nuisance; the `O` witness keeps propensity common and deletes an outcome perturbation. Their public finite-family reductions independently certify target separation, observation distance, public-budget membership, envelope bounds, exact variance, and all-`n` closure. The mechanism comparison is printed in the [main-text lower section](../paper/master_r12/main.tex).

The primary contribution is their matching necessity. The `q`, `ab`, and `M` components and the TAME upper architecture retain their prior-work attribution.

## Proof-obligation and validation records

| Record | What it contributes |
|---|---|
| [MANUSCRIPT_CLAIM_LEDGER.md](../paper/master_r12/MANUSCRIPT_CLAIM_LEDGER.md) | claim-to-location and scope-guard map |
| [ASSUMPTION_LEDGER.md](../paper/master_r12/ASSUMPTION_LEDGER.md) | assumption and theorem-field map |
| [PROOF_LOCATION_INDEX.md](../paper/master_r12/PROOF_LOCATION_INDEX.md) | compact external proof navigation |
| [PROOF_REPLAY_AUDIT.md](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_REPLAY_AUDIT.md) | final bounded replay of events, denominators, selector, fallback, and constants |
| [PROOF_EVENT_LEDGER.tsv](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_EVENT_LEDGER.tsv) | finite event/conditioning/failure/downstream-use bookkeeping |
| [TEST_REPORT.md](../audit/plm_4b_c7_final_bounded_revision_r0/TEST_REPORT.md) | recorded regression, mutation, build, and render evidence |
| [POSITIONING_AUDIT.md](../audit/plm_4b_c7_final_bounded_revision_r0/POSITIONING_AUDIT.md) | contribution hierarchy and nonclaim check |

Tests corroborate the proof but do not prove it. AI-assisted reviews and internal proof audits do not establish independent external-human verification; the recorded author sign-off is a separate responsibility statement.

## Public-source exclusions

The exclusion ledger records the current files below as sensitive:

- `paper/master_r12/appendices/A_model_quantifiers.tex`;
- `paper/master_r12/appendices/B_upper_proof.tex`;
- the Candidate-C10 copies of those files; and
- the current `test_revision.py` and `verify_build.py` validation scripts.

Their payloads are not reconstructed or quoted here. Use [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv) for accounting, not as a substitute for the missing proof source. This limitation is why the public mirror cannot support a clean current build or complete R12/C10 validation replay. All substantive main text ends on page 9 and page 10 starts non-counted material. Author review and responsibility are recorded; independent external-human peer review or audit is not established.
