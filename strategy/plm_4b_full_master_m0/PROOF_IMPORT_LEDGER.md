# Proof-Import Ledger

Freeze time: `2026-08-14T18:37:50.2490575+08:00`.

Status: `PLANNED LOCATORS FROZEN; POST-IMPORT VERIFICATION MAY BE APPENDED`.

`Reorganized` means faithful conversion into self-contained LaTeX with added
local definitions/explanation but no new theorem claim. All source audits
listed below were independently passed before M0.

| Paper ID | Authority source and SHA-256 | Source locator | Import mode | Frozen LaTeX locator | Assumptions | Pre-import audit |
|---|---|---|---|---|---|---|
| Def. 1 / M1 | `FORMAL_MODEL_M1.md`, `28D8DC77C09A08330E8DE3A6209F46B1B8EA6C97D8E78277036C34E4B6D55AD1` | M1 convention; four layers | reorganized | `sections/02_problem_setup.tex`; App. A | bounded PLM; fixed countable pointwise-dense representation | passed |
| Lemma A.1 | `MEASURABLE_ORACLE_INTERFACE.md`, `E7B5EAE4AD17AFC7BDE88A5E236B9F75A26C9EEDB5043BA333E0C693729184D9` | initial ERMs; O/R rational programs | reorganized | `appendices/A_notation_m1_quantifiers.tex` | M1; finite continuous/coercive objectives | passed |
| Lemma C.1 | `CONSTANT_DEPENDENCY_DAG.md`, `E889AEBACD585C770FF6A6B24ECC72D6F9408CEA0537D8F4D000C6AC5F519C05` | nodes 1--17 | near-verbatim equations | `appendices/C_complete_upper.tex` | fixed regularity tuple | passed |
| Lemma C.2 | `INITIAL_FIT_AND_SELECTOR_LEMMA.md`, `D774ECB59DF3B0198C47218C889D76D466F309A6CFE36A3269DCC2110ADE64F3` | localized event and initial fits | reorganized | `appendices/C_complete_upper.tex` | M1; all-radii regularity | passed |
| Lemma C.3 | `O_CALIBRATION_LEMMA.md`, `3572C060BD3720F395E4922FD1D288C7C02A42647BE0C17FC3AF6AD73076E4F2` | O comparator/calibration | reorganized | `appendices/C_complete_upper.tex` | O-safe cell; fixed event | passed |
| Theorem 4(O) | `O_ORACLE_PROOF.md`, `DB8665C59A0CAFD4A81F6713A2131C546239E3C08FB4C0D185300FAFDDB6E1AC` | equations (1)--(6) | reorganized | `appendices/C_complete_upper.tex` | O-safe cell; M1 | passed |
| Lemma C.4 | `R_CALIBRATION_LEMMA.md`, `602EB3631B0CD304BDDA0322D4F56EFDF803EA66F408B5C557675664430387F5` | R comparator/calibration/denominator | reorganized | `appendices/C_complete_upper.tex` | R-safe cell; sample split | passed |
| Theorem 4(R) | `R_ORACLE_PROOF.md`, `6DEF64685ABA25B7707CD7D33CE841C3DC3E3189B7C77CF75FAD514DF66ED270` | equations (1)--(5) | reorganized | `appendices/C_complete_upper.tex` | R-safe cell; M1 | passed |
| Lemma C.5 | `TAIL_TO_EXPECTATION.md`, `2B7488F66B232F12B42A0CE4B4C638FA38D6A6027244BC61D532FE879E2DEF76` plus R3 oracle tails | tail integral | reorganized | `appendices/C_complete_upper.tex` | clipped loss; registered tail | passed |
| Lemma C.6 | `TAME_ONLY_SELECTOR.md`, `4A8E4D41A0326D8D5E49AECDAF9490B401698C5A624A6FB6FE69D6533E342041` | public O/R selector | near-verbatim proof | `appendices/C_complete_upper.tex` | public budgets | passed |
| Lemma C.7 | `FALLBACK_PARTITION.md`, `45FC493D86C822CA04C5355D37BF6965872D1966B1BF956619E22325D1726BEA` | four exhaustive cells | reorganized with R3 constants | `appendices/C_complete_upper.tex` | fixed safe radius | passed |
| Theorem 4 | `GLOBAL_UPPER_THEOREM.md`, `EBFBDB52157F81820A53A5100501AD8B69D3DD667CC8CDB7D831769D4DD1DD55` | global M1 upper | reorganized | `sections/05_matching_upper.tex`; App. C | M1; public budgets | passed |
| Lemma D.1 | `MASTER_ORIENTATION_LEMMA.md`, `564ED60E4E9CB84683B2602165162B7839161DAEFEACB0E86D5BB840598A5B37` | equations (1)--(6) | near-verbatim proof | `appendices/D_outcome_orientation_lower.tex` | finite Walsh system; legal channel checked separately | passed |
| Theorem 2 (O) | `OUTCOME_APPR_PROP_STOC_LOWER.md`, `2ECC2D00DB1FB5516BE5CA2F1E5E3EBA20456B217F6E5FEDDBB1510A81840D94` | O.1--O.6 and boundary branches | reorganized | `sections/04_capacity_mechanisms.tex`; App. D | frozen model; all budgets and n | passed |
| Theorem 3 (P) | `OUTCOME_STOC_PROP_APPR_LOWER.md`, `79BF2388AC48BED961FFD74D7F7CA0D0E4664047078423A516CDB518BFC79A9B` | P.1--P.7 and variance legality | reorganized independently | `sections/04_capacity_mechanisms.tex`; App. E | frozen model; binary-treatment safety | passed |
| Lemma F.1 | `UNIFIED_LOWER_ENVELOPE.md`, `E41C8D046237D54CD09634150B42F214D55D0C2F070C1F64875CE3CBE9B16822` | legal max-to-sum combination | near-verbatim proof | `appendices/F_lower_combination.tex` | same outer-supremum minimax number | passed |
| Source lower | Gu et al. Appendix Theorem A.1; source ledger `1DFDC1BF36599845D7AA41DC66D5A3432253BEC07C1B820FA79C99A5B79E5CC1` | inherited `q+AB+M` lower | precise citation, not re-proved | `appendices/F_lower_combination.tex` | source four-budget model; M1 finite subclasses | primary full text verified |
| Lemma 5 / V | `ALGEBRAIC_EQUIVALENCE.md`, `6B9EAF1062F6D2C5EE3675568290442B871FF9582D292D20528F6111D64689D5` | lower comparison and six regimes | reorganized | `appendices/G_rate_algebra.tex` | budgets in `[0,1]^4` | passed |
| Lemma 5 / W | `D_REDUNDANCY_LEMMA.md`, `8C75B7DE4BE28309FEE392B20F080F86809018B4377288D0ACE7DD37ADE70C01` and `THEOREM_HIERARCHY.md`, `EE1B069F5B8CC8C0B8567155C0CF382AA6EAC0B2640B523BC0EF371CB03F061C` | `X/5 <= W <= 24X` | explicit proof from V and redundancy lemma | `appendices/G_rate_algebra.tex` | budgets in `[0,1]^4` | passed |
| Corollary 1 | `POSITIVE_THICKENING.md`, `E6F7136A5D21619102CAA0AEEDCB9854FED1261F019F670584936C72CE4359D3` | O/P thickening | reorganized | `appendices/H_thickening_and_regimes.tex` | declared unused budgets | passed |
| Phase rays | `RATE_REGIME_MAP.md`, `3BF0F245A888CBD54C4B2B01C13EBB9CB453993CC715F1BCC44C5F9ADE61BD50` | dominance rays and polynomial gaps | exact calculation | `sections/03_main_characterization.tex`; App. H | certified rate law | passed |
| Boundary audit | `COUNTEREXAMPLE_AUDIT.md`, `1D4F1B18F0C120220F4E534B4EC26D0D91009F8E25E96067C7496AC448114478`; R3 `BF1B8BA553C259302DC06DF39B1215D434A7B301A1492E198E6CFEA7DB4378C8` | zero/small-n/selector boundaries | reorganized | `appendices/I_proof_and_boundary_audits.tex` | frozen theorem/package | passed |
| Main Theorem 1 | `THEOREM_HIERARCHY.md`, `EE1B069F5B8CC8C0B8567155C0CF382AA6EAC0B2640B523BC0EF371CB03F061C` | main M1 theorem and dependencies | assembled only after all nodes | `sections/03_main_characterization.tex`; App. B | M1; fixed regularity tuple | passed |

The literal O/R program definitions are imported from
`FROZEN_TAME_ONLY_ESTIMATOR.md`
(`9C114D75BFF39F912764A2602B701A727D4B60ACCD6B1CBCA0B076909D51EDF2`) and updated only by the controlling R3 symbolic
constants/tolerance in `FROZEN_SYMBOLIC_CONSTANT_ESTIMATOR.md`
(`AA4931F50DC9C2E6422819DA9298334E1D9B8315B664192F08B7440225C6478B`). They are estimator definitions, not novelty evidence.

## Post-import verification — 2026-08-14

This section is the append-only verification authorized by the frozen status;
it does not amend a gate, source authority, theorem statement, or assumption.
The pre-import filenames above were planning locators. During evidence-first
integration, the final appendix names were aligned with the required A--I
master structure, with C split internally into C1/C2 to avoid a duplicate
upper-theorem definition.

| Imported block | Final LaTeX locator | Verification |
|---|---|---|
| M1 model, quantifiers, and measurable representation | `appendices/A_notation_m1_quantifiers.tex` | statement and selector interface present |
| Main theorem assembly | `appendices/B_main_theorem_assembly.tex` | lower and upper constants combined without adding experiments |
| O/R upper program, constants, calibration, fallback, and expectation lift | `appendices/C_complete_upper.tex`, including `C1_upper_O.tex` and `C2_upper_R.tex` | complete proof chain present; no TAME theorem substituted for the independent M1 proof |
| O directional lower | `appendices/D_outcome_orientation_lower.tex` | exact channel, class membership, divergence, testing, boundaries present |
| P directional lower | `appendices/E_propensity_orientation_lower.tex` | independent construction and residual-variance legality present |
| Source lower and max-to-sum combination | `appendices/F_lower_combination.tex` | source theorem precisely attributed; combination acts on one minimax number |
| `V`/`W` algebra | `appendices/G_rate_algebra.tex` | six regimes and `W<=4V` proof present |
| Positive thickening and phase rays | `appendices/H_thickening_and_regimes.tex` | positive unused-budget witnesses and routing boundary present |
| Constant DAG, Borel selectors, reproduction, and boundary audit | `appendices/I_proof_and_boundary_audits.tex` | forward dependencies, nonattainment, zero budgets, and small samples present |

Independent checks after integration found zero undefined references or
citations, zero multiply defined labels, zero forbidden proof-shortcut
phrases, and no discrepancy with the authority hashes recorded at freeze.
The complete proof appears in the compiled master PDF rather than being
asserted only by this ledger.
