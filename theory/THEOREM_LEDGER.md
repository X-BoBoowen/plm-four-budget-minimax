# Project Theorem Ledger

This root ledger records controlling theorem assets created after its
initialization. Historical theorem-specific ledgers remain authoritative for
their own lineages.

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-MIXED-LB-P1-CORE` | For `n>=4^16`, `rho=n^-1/16`, Appendix A.1 expected-absolute PLM minimax risk satisfies `m(n,(rho,0),(0,rho)) >= rho^2/512` with `2n` observations and public `n`-dependent finite classes | **Validated** under the disclosed source zero-boundary convention; two analytic second-moment derivations and exact transcription tests pass | `NO DIRECT COLLISION FOUND; MATERIAL INTERFACE GAP CERTIFIED`; fuzzy mechanism has close ancestors | inactive theorem asset; scientific allocation, novelty priority, Idea, Program and paper credit `0` | `theory/plm_mixed_lb_p1/FULL_PROOF.md`; `literature/plm_mixed_lb_p1/NOVELTY_VERDICT.md` |
| `PLM-MIXED-LB-P1-RANGE` | For universal constants and `C_0 n^-1/2 <= rho^2 <= 1/16`, same face has rate `n^-1/2+rho^2` | **Validated proposition**, separate from frozen Core; source upper and parametric lower supply matching terms | Same one-face lineage; not a four-budget characterization | inactive supporting asset; all allocation credits `0` | `theory/plm_mixed_lb_p1/RANGE_AND_MATCHING_COROLLARY.md` |

Controlling terminal: `THEOREM CORRECT AND DISTINCT, BUT BELOW ICLR PAPER FLOOR`.

## PLM-4B-CHAR-K2 characterization package

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-CHAR-K2-O` | Global lower `m(n,(a,s),(b,t)) >= c_O t(a wedge t)` for all legal budgets and all `n` | **Validated**; explicit mixture branch gives `ut/512`, parametric branch closes the complement | P1 is an exact face specialization; fuzzy mechanism inherited | active characterization-package theorem; no priority/paper credit | `theory/plm_4b_char_k2/OUTCOME_APPR_PROP_STOC_LOWER.md` |
| `PLM-4B-CHAR-K2-P` | Global lower `m(n,(a,s),(b,t)) >= c_P s(b wedge s)` | **Validated**; explicit mixture gives `vs/2048` with independent treatment-variance audit | materially non-symmetric orientation; no direct reduction found | active characterization-package theorem; no priority/paper credit | `theory/plm_4b_char_k2/OUTCOME_STOC_PROP_APPR_LOWER.md` |
| `PLM-4B-CHAR-K2-FULL` | `m` conjecturally equivalent to `q+AB+M+t(a wedge t)+s(b wedge s)` on `[0,1]^4` | **Not promoted to theorem after R1**: global lower and algebra remain validated; frozen global-upper selector is refuted by an exact singleton class pair | `NO DIRECT OR ROUTINE CHARACTERIZATION COLLISION FOUND`; source-level and measurable-selector gaps remain | Formal Idea approved at `55%`; Program, abstract and paper credit `0` | `theory/plm_4b_upper_r1/GLOBAL_UPPER_THEOREM.md`; `strategy/plm_4b_upper_r1/FINAL_DECISION.md` |

K2 controlling terminal: `FULL FOUR-BUDGET CHARACTERIZATION SIGNAL`.
P1's historical terminal remains unchanged as a lineage record; its
zero-allocation consequence was superseded by PI decision D-0192.

## PLM-4B-UPPER-R1 audit result

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-UPPER-R1-FROZEN` | Frozen measurable A/D/O/R selector claimed `sup_P E|hat_beta-beta|<=C L_star` globally | **Refuted for the frozen estimator**: D is uniquely selected on a legal rational singleton family and has loss `1` while `L_star->0` | Terminal C; does not refute another selector or the minimax characterization | audit closed; theorem/Program credit `0` | `theory/plm_4b_upper_r1/BRANCH_SELECTION_LEMMA.md`; `strategy/plm_4b_upper_r1/FINAL_DECISION.md` |

R1 controlling terminal:
`UPPER REDUCTION FAILS AT BRANCH SELECTION OR HCS INTERFACE`.

## PLM-4B-UPPER-R2 TAME-only audit result

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-UPPER-R2-ALGEBRA` | For every budget point, with `W=min{T_mu,T_pi}` and `V=min{A,D,T_mu,T_pi}`, `V<=W<=4V`; hence `W` is universally equivalent to the K2 target `X` | **Validated analytic theorem** | Shows A/D procedures are rate-redundant; does not execute or revive them | supporting theorem asset; no standalone Program/paper credit | `theory/plm_4b_upper_r2/D_REDUNDANCY_LEMMA.md` |
| `PLM-4B-UPPER-R2-GLOBAL` | Frozen O/R-only estimator plus constant fallback claimed global expected-L1 risk `O(L_star)` | **Conditional only**: selector, fallback, HCS, Layer-S reduction, tail and quantifier logic pass; exact independent O/R constant-level proofs are incomplete | Terminal B; no selector/fallback counterexample; R1 estimator remains closed | Formal Idea retained at `55%`; Program and paper credit `0` | `theory/plm_4b_upper_r2/GLOBAL_UPPER_PROOF.md`; `strategy/plm_4b_upper_r2/FINAL_DECISION.md` |

R2 controlling terminal:
`TAME-ONLY RATE REDUCTION VALID CONDITIONAL ON UNPROVED SOURCE THEOREM`.

## PLM-4B-UPPER-R3 symbolic-constant/measurable-oracle result

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-UPPER-R3-M1-UPPER` | For public pointwise measurable/separable M1 class representations, the frozen symbolic-constant O/R estimator satisfies `sup_P E|hat_beta-beta| <= C(q+X)` uniformly over legal budgets and `n` | **Validated under explicit M1 restriction**; independent O/R proofs, acyclic constants, measurable approximate minimizers and expected-risk lift close without TAME Theorem 3.1 | Removes R2's source-proof dependency but does not cover literal arbitrary set-valued classes | Formal Idea retained at `55%`; Program/paper credit `0` | `theory/plm_4b_upper_r3/GLOBAL_UPPER_THEOREM.md`; `theory/plm_4b_upper_r3/MEASURABLE_ORACLE_INTERFACE.md` |
| `PLM-4B-UPPER-R3-M1-CHAR` | Matching four-budget minimax characterization restricted to M1 | **Validated restricted theorem**; K2 finite lower families are M1 | Original arbitrary-class characterization remains unproved because M1 equivalence is not established | supporting restricted theorem; no automatic Program approval | `theory/plm_4b_upper_r3/FULL_CHARACTERIZATION.md`; `strategy/plm_4b_upper_r3/FINAL_DECISION.md` |

R3 controlling terminal:
`UPPER PROOF VALID ONLY UNDER AN EXPLICIT MEASURABILITY/SEPARABILITY RESTRICTION`.

## PLM-4B-PROGRAM-F0 formal M1 theorem package

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-PROGRAM-F0-M1-MAIN` | For the public M1 model, `m_M1(n,(a,s),(b,t)) asymp n^-1/2+(a+s^2)(b+t^2)+(s wedge t)^2+t(a wedge t)+s(b wedge s)` uniformly on the legal four-budget cube | **Validated matching characterization**: R3 supplies the M1 upper; K2 finite M1 families supply the lower | O/R proof route closed; R1/R2 failures are historical and are not dependencies | Formal Program `1`, Formal Idea `1`; ICLR paper floor cleared; novelty-priority and paper credit `0` | `theory/plm_4b_program/THEOREM_HIERARCHY.md`; `strategy/plm_4b_program_f0/FINAL_DECISION.md` |
| `PLM-4B-PROGRAM-F0-CAPACITY` | The O/P terms are independent direction-specific capacity truncations; omitting either gives polynomially wrong rates on explicit budget sequences, and positive thickening preserves the mechanisms | **Validated structural interpretation of proved lower and algebraic assets** | Not an adaptive-budget theorem and not an arbitrary-class theorem | Included in the formal Program; no standalone priority claim | `theory/plm_4b_program/RATE_REGIME_MAP.md`; `theory/plm_4b_program/MECHANISM_INTERPRETATION.md` |

F0 collision verdict through 2026-08-14:
`NO DIRECT OR ROUTINE THEOREM COLLISION IDENTIFIED; PRIORITY NOT CLAIMED`.

F0 controlling terminal:
`PROGRAM CLEARS NOVELTY AND ICLR PAPER FLOOR`.

## PLM-4B-AB-NATIVE-K9 exact-variance approximation-product lower

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-AB-NATIVE-K9` | For every fixed strict-interior `rho`, every `n>=1` and every `(a,s,b,t) in [0,1]^4`, the authoritative Q1/M1 expected-L1 PLM minimax risk satisfies `R_n,rho^pair(a,s,b,t)>=c_ab,rho ab`, with `c_ab,rho=min{3m_rho/(8192v_-),3d_rho/32}>0` | **Certified**; exact same-variance three-point family, singleton public M1 pair, atomwise common reference, two compatible Gram derivations, finite mixture testing and native-`q` closure | classical fuzzy-hypothesis lineage; Gu (2026) Prop. 2.3 is a high-risk near neighbor, but no direct/routine implication of the full frozen field conjunction was found | internal lower-component certificate; novelty, priority, standalone Program/paper and submission credit `0` | `theory/plm_4b_ab_native_k9/RESULT.md`; `literature/plm_4b_ab_native_k9/COLLISION_MATRIX.md` |

K9 controlling terminal:
`NATIVE EXACT-VARIANCE M1/Q1 ab LOWER CERTIFIED`.

Mandatory scope statement:
`ab CERTIFIED; M=(s wedge t)^2 REMAINS THE SOLE UNCERTIFIED LOWER COMPONENT`.

Formal progress remains exactly `70%` pending PI acceptance. K9 does not
assemble or restore a headline theorem and authorizes no `M` execution,
Candidate/manuscript change, experiment, upload or submission.

## PLM-4B-COMMON-STOCHASTIC-K10 exact-variance common-stochastic lower

| Theorem ID | Exact scope | Proof status | Lineage status | Allocation/credit | Controlling files |
|---|---|---|---|---|---|
| `PLM-4B-COMMON-STOCHASTIC-K10` | For every fixed strict-interior `rho`, every `n>=1`, and every `(a,s,b,t) in [0,1]^4`, the authoritative Q1/M1 expected-L1 PLM minimax risk satisfies `R_n,rho^pair(a,s,b,t)>=c_M,rho(s wedge t)^2`, with explicit positive `c_M,rho=min{m_rho/[8192(v_-+m_rho^2/16)],c_q,rho/4}` | **Certified**; exact common-variance three-point family, two separately budgeted public finite M1 classes, atomwise common reference, independent G1/G2 Gram routes, exact finite-mixture testing and native-`q` all-`n` closure | common-stochastic squared rate and sparse/fuzzy mechanism are prior art; Gu et al. Theorem A.1 and Gu Proposition 2.3 are direct phenomenon-level/high-overlap ancestors | internal final lower-component certificate; novelty, priority, method, standalone Program/paper and submission credit `0` | `theory/plm_4b_common_stochastic_k10/RESULT.md`; `literature/plm_4b_common_stochastic_k10/COLLISION_MATRIX.md` |

K10 controlling terminal:
`NATIVE EXACT-VARIANCE M1/Q1 COMMON-STOCHASTIC LOWER CERTIFIED`.

Mandatory scope statement:
`M=(s wedge t)^2 CERTIFIED; ALL LOWER COMPONENTS ARE INDIVIDUALLY CERTIFIED; HEADLINE ASSEMBLY REMAINS PENDING`.

Formal progress remains exactly `75%` pending later PI acceptance.  K10 does
not assemble the headline theorem, alter any Candidate/master/appendix, or
authorize manuscript, experiment, upload, or submission work.

## PLM-4B-STRATIFIED-HEADLINE-K11 assembled theorem

| Theorem ID | Exact scope | Proof status | Collision/credit status | Controlling files |
|---|---|---|---|---|
| `PLM-4B-K11-E` | If `v_->B0^2`, the authoritative bounded residual/variance experiment is empty | **Proved** by conditional second-moment domination | model-geometry statement; no separate novelty credit | `theory/plm_4b_stratified_headline_k11/BOUNDARY_PHASE_THEOREM.md` |
| `PLM-4B-K11-I` | For fixed `rho` with `0<v_-<B0^2`, all `n>=1` and all four known budgets, `c_rho(q+X)<=R_n,rho^pair<=C_rho(q+X)` | **Assembled and audited**; upper K3-R1 plus q/P/O/ab/M maximum and K8 algebra; `c_rho=c_min,rho/10` | no direct/routine full-headline collision found; O/P and matching law are candidate paper-level differential, no firstness claim | `theory/plm_4b_stratified_headline_k11/STRATIFIED_MAIN_THEOREM.md`; `theory/plm_4b_stratified_headline_k11/PROOF_AUDIT.md` |
| `PLM-4B-K11-S` | If `v_-=B0^2`, all nonempty public pairs and budgets satisfy `3/(128sqrt(n))<=R<=1/sqrt(2n)` | **Proved/import-audited**; envelope equality identifies `pi=0` and a bounded moment | enlarged-envelope boundary statement; does not contradict differently scoped source theorems | `theory/plm_4b_stratified_headline_k11/BOUNDARY_PHASE_THEOREM.md` |

K11 controlling terminal:
`STRATIFIED HEADLINE THEOREM ASSEMBLED — ICLR PAPER FLOOR CLEARED`.

Exact meaning:
`CORRECTED HEADLINE THEOREM VALIDATED; CANDIDATE-C1 RECONSTRUCTION MAY BE REQUESTED`.

Formal progress is `82%` until separate PI adoption of any proposed `88%`
milestone. Candidate-C1, manuscript revision, experiment, upload and submission
remain unauthorized.

## PLM-4B-PROOF-COMPLETE-R1 manuscript-level closure

| Theorem ID | Exact scope | Proof status | External dependency | Controlling files |
|---|---|---|---|---|
| `PLM-4B-R1-E` | If `v_->B0^2`, the bounded experiment is empty | **Complete Type A proof** | none | Appendix H; proof matrix E0 |
| `PLM-4B-R1-I-UPPER` | For fixed strict-interior rho, every public M1 pair, all known budgets and all n, one public Borel rule has risk at most `C_rho(q+X)` | **Complete manuscript proof** | Lemma 4 only: exact Bartlett--Bousquet--Mendelson Theorem 2.1 transfer | Appendix B; matrix U01--U20 |
| `PLM-4B-R1-I-LOWER` | The native Q1/M1 outer-pair risk is at least `c_rho(q+X)` for all budgets and all n | **Complete Type A proof** | none | Appendices C--G; matrix L/Q/P/O/A/M leaves |
| `PLM-4B-R1-S` | At `v_-=B0^2`, every legal pair has the moment upper and one explicit singleton pair supplies the outer lower at parametric order | **Complete Type A proof** | none | Appendix H; matrix B01--B02 |

R1 does not alter the K11 theorem field, sample convention, loss, fixed-rho constant dependency, public M1/Q1 access, or attribution.  It replaces compressed/internal proof locators with an independently checkable appendix and corrects the ab lower constant to a smaller valid factor with denominator 16384.

R1 controlling terminal:
`FULL PROOF APPENDIX CERTIFIED — HUMAN AUDIT PACKAGE MAY BE REQUESTED`.

Independent human verification remains pending; submission-ready theorem credit is zero.
