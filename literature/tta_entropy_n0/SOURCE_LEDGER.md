# TTA-ENTROPY-N0 Primary-Full-Text Source Ledger

All entries below were inspected at primary full-text level.  `N-coverage`
means theorem relationship, not endorsement or novelty credit.

## S01 — Ben-David, Lu, Luu, and Pál (2010)

- **Title / venue / URL:** *Impossibility Theorems for Domain Adaptation*, AISTATS 2010, [PMLR](https://proceedings.mlr.press/v9/david10a.html).
- **Information:** labeled source sample, unlabeled target sample; no target labels.
- **Shift / class / risk:** binary DA, including covariate-shift impossibility; arbitrary DA learner and zero-one error.  Reweighting examples study a particular paradigm.
- **Theorem/mechanism:** indistinguishable tasks/no-free-lunch constructions; covariate shift alone is insufficient, and reweighting can improve one task while harming another.
- **Source retained / target observed:** full finite source labels retained; target covariates observed.
- **N-coverage:** general ancestor of N1/N2 and directly adjacent opposite-action mechanism.
- **Exact difference:** broader algorithm/access and zero-one loss, but its hard instances may exploit support/sample limitations rather than the N0 eight-atom coarsening; it does not state the entropy/prediction-summary derivative theorem verbatim.
- **Verdict:** `EQUIVALENT ANCESTOR`; together with S02 it makes the proposed coarsened-summary theorem a routine specialization.

## S02 — Garg, Balakrishnan, Lipton, Neyshabur, and Sedghi (2022)

- **Title / venue / URL:** *Leveraging Unlabeled Data to Predict Out-of-Distribution Performance*, ICLR 2022, [arXiv primary manuscript](https://arxiv.org/abs/2201.04234).
- **Information:** fixed classifier, labeled source/validation distribution and unlabeled target; ATC uses source confidence threshold and target confidence or negative-entropy scores.
- **Shift / class / risk:** multiple unknown shift families; fixed classifier; target accuracy/zero-one error.
- **Theorem/mechanism:** Proposition 1 says target accuracy is identifiable exactly when the target conditional is identified by the available source joint and target marginal; the proof constructs two target conditionals compatible with the same observations.  Under full-support covariate shift, importance weighting identifies risk.
- **Source retained / target observed:** full source joint and target covariates in the information theorem; prediction scores in ATC.
- **N-coverage:** the core conditional-identifiability theorem directly subsumes the logic of N1/N2 after taking the observed feature to be the coarsened prediction summary; ATC explicitly includes negative entropy/confidence.
- **Exact difference:** it targets classifier accuracy, not the derivative of one update, and does not print the eight-atom N2 table.  Extending the same conditional-risk argument to a fixed pre/post loss contrast is immediate; our restricted source summary is weaker than its full-source positive covariate-shift interface.
- **Verdict:** `EQUIVALENT CENTRAL COLLISION`.

## S03 — Gulrajani and Hashimoto (2022)

- **Title / venue / URL:** *Identifiability Conditions for Domain Adaptation*, ICML 2022, [PMLR](https://proceedings.mlr.press/v162/gulrajani22a.html).
- **Information:** source/target distributions and a domain-map class.
- **Shift / class / risk:** bijective domain mapping, principally linear maps; downstream performance and uncertainty.
- **Theorem/mechanism:** spurious maps/symmetries produce observational nonidentifiability; third-moment and structural conditions can certify identifiability.
- **Source retained / target observed:** richer distributional information than N0; unlabeled target features are observed.
- **N-coverage:** conceptual N3 ancestor, not a direct fixed-update certificate theorem.
- **Exact difference:** map identifiability rather than hidden correctness within prediction strata.
- **Verdict:** `ADJACENT IDENTIFIABILITY LINEAGE`; weakens novelty of the generic boundary story but is not the controlling direct collision.

## S04 — Schirmer, Jazbec, Naesseth, and Nalisnick (2025)

- **Title / venue / URL:** *Monitoring Risks in Test-Time Adaptation*, NeurIPS 2025, [official PDF](https://proceedings.neurips.cc/paper_files/paper/2025/file/746960ad49ddb47248970a0e1404230c-Paper-Conference.pdf).
- **Information:** evolving TTA model, source calibration data and unlabeled test inputs; uncertainty/loss proxy.
- **Shift / class / risk:** sequential TTA; zero-one and Brier risks.
- **Theorem/mechanism:** risk monitoring bounds require a proxy-separability/source-to-test association condition; the guarantee is not derived from a scalar uncertainty marginal alone.
- **Source retained / target observed:** source labels/calibration retained; target inputs and proxy scores observed.
- **N-coverage:** field-level positive counterpart to N1/N2 and the proposed N3 intuition.
- **Exact difference:** it assumes/controls proxy--loss association rather than proving the N0 two-world impossibility or minimality.
- **Verdict:** `STRONG ADJACENT COLLISION ON MESSAGE`; already makes the missing association explicit.

## S05 — Klivans, Stavropoulos, and Vasilyan (2024)

- **Title / venue / URL:** *Testable Learning with Distribution Shift*, COLT 2024, [PMLR](https://proceedings.mlr.press/v247/klivans24a.html).
- **Information:** labeled source examples and unlabeled target covariates.
- **Shift / class / risk:** unrestricted target marginal subject to accept/reject tests; structured concept classes and zero-one error.
- **Theorem/mechanism:** localized/moment tests certify performance for specific classes; matching lower bounds delimit testable learning.
- **Source retained / target observed:** full source labels and target features.
- **N-coverage:** N3-adjacent positive boundary with much richer observables.
- **Exact difference:** not entropy marginal and not a fixed update; it demonstrates that nontrivial certification uses localized structure.
- **Verdict:** `DISTINCT BUT RENDERS “USE LOCAL INFORMATION” NON-NOVEL AS A GENERAL DESIGN MESSAGE`.

## S06 — Zhao, Liu, Alahi, and Lin (2023)

- **Title / venue / URL:** *On Pitfalls of Test-Time Adaptation*, ICML 2023, [PMLR](https://proceedings.mlr.press/v202/zhao23d.html).
- **Information:** deployed TTA inputs and method outputs in benchmark studies.
- **Shift / class / risk:** multiple TTA algorithms and distribution shifts; classification performance.
- **Theorem/mechanism:** systematic empirical failure modes, hyperparameter/model-selection difficulty, and possible harmful adaptation.
- **Source retained / target observed:** method-dependent; target inputs observed without labels.
- **N-coverage:** N0/natural-phenomenon support only.
- **Exact difference:** no exact summary-interface impossibility or two-world N2 theorem.
- **Verdict:** `NO THEOREM COLLISION; N0 PHENOMENON ALREADY KNOWN`.

## S07 — Park, Bastani, Weimer, and Lee (2020)

- **Title / venue / URL:** *Calibrated Prediction with Covariate Shift via Unsupervised Domain Adaptation*, AISTATS 2020, [PMLR](https://proceedings.mlr.press/v108/park20b.html).
- **Information:** labeled training examples and unlabeled target examples.
- **Shift / class / risk:** covariate shift; probabilistic calibration.
- **Theorem/mechanism:** importance weighting/density-ratio correction, combined with representation alignment.
- **Source retained / target observed:** full source labels and target features.
- **N-coverage:** positive access-separation counterpart to N2.
- **Exact difference:** seeks calibration under richer access, not a no-harm update certificate.
- **Verdict:** `NO DIRECT COLLISION`; confirms that the eight-atom impossibility disappears when the discarded association is retained.

## S08 — You, Wang, Long, and Jordan (2019)

- **Title / venue / URL:** *Towards Accurate Model Selection in Deep Unsupervised Domain Adaptation*, ICML 2019, [PMLR](https://proceedings.mlr.press/v97/you19a.html).
- **Information:** labeled source validation information, unlabeled target data, learned adapted representation.
- **Shift / class / risk:** deep UDA; target-risk estimation for model selection.
- **Theorem/mechanism:** Deep Embedded Validation uses importance weighting and control variates to obtain an unbiased bounded-variance estimate under its conditions.
- **Source retained / target observed:** source labels and target features retained.
- **N-coverage:** positive, richer-interface counterpart; no N1/N2 impossibility.
- **Exact difference:** model selection estimator rather than sign certification for a fixed entropy update.
- **Verdict:** `NO DIRECT COLLISION`; reinforces the access distinction.

## S09 — Amoukou, Bewley, Mishra, Lecue, Magazzeni, and Veloso (2024)

- **Title / venue / URL:** *Sequential Harmful Shift Detection Without Labels*, NeurIPS 2024, [official page](https://proceedings.neurips.cc/paper_files/paper/2024/hash/e9721921b799b6ea98d37f9e77f1a7fe-Abstract-Conference.html).
- **Information:** an error-estimator proxy and sequential unlabeled production data.
- **Shift / class / risk:** covariate, label, and natural shifts; harmful-error change detection.
- **Theorem/mechanism:** sequential testing provides false-alarm/power behavior using a learned error proxy; aggregate distribution shift alone is distinguished from harmful shift.
- **Source retained / target observed:** a trained proxy carries source-supervised association; target features feed it.
- **N-coverage:** message-level N1/N3 adjacency.
- **Exact difference:** does not prove universal marginal insufficiency; it adds the very loss-association signal omitted by N0.
- **Verdict:** `ADJACENT POSITIVE WORK; NO EXACT COLLISION`.

## S10 — Deng, Suh, Gould, and Zheng (2023)

- **Title / venue / URL:** *Confidence and Dispersity Speak: Characterizing Prediction Matrix for Unsupervised Accuracy Estimation*, ICML 2023, [PMLR](https://proceedings.mlr.press/v202/deng23e.html).
- **Information:** unlabeled target prediction matrix; confidence and class dispersity.
- **Shift / class / risk:** fixed deep classifiers under multiple shifts; target accuracy estimation.
- **Theorem/mechanism:** nuclear-norm prediction statistics and empirical accuracy correlations, with limitations under imbalance.
- **Source retained / target observed:** predictions rather than labels; full prediction matrix, not only entropy.
- **N-coverage:** practical N2 target but no unconditional impossibility theorem.
- **Exact difference:** empirical estimator/characterization, not an information-theoretic guarantee.
- **Verdict:** `NO DIRECT COLLISION`; shows the interface is practically studied, but not that its unconditional guarantee is plausible.

## S11 — Press, Schneider, Kümmerer, and Bethge (2023)

- **Title / venue / URL:** *RDumb: A Simple Approach that Questions Our Progress in Continual Test-Time Adaptation*, NeurIPS 2023, [official page](https://proceedings.neurips.cc/paper_files/paper/2023/hash/7d640f377893fc5f22b5610e175ef7c3-Abstract-Conference.html).
- **Information:** continual unlabeled test stream and TTA state.
- **Shift / class / risk:** continual image-corruption TTA; classification error.
- **Theorem/mechanism:** benchmark evidence that many methods collapse and reset baselines compete strongly.
- **Source retained / target observed:** target inputs; method-dependent source model state.
- **N-coverage:** N0/collapse phenomenon only.
- **Exact difference:** no certificate impossibility or prediction-marginal equivalence theorem.
- **Verdict:** `NO THEOREM COLLISION; FAILURE PHENOMENON ALREADY ESTABLISHED`.

## S12 — Park, Won, Ro, and Kim (2025)

- **Title / venue / URL:** *Rethinking Entropy in Test-Time Adaptation: The Missing Piece from Energy Duality*, NeurIPS 2025, [official page](https://proceedings.neurips.cc/paper_files/paper/2025/hash/435422305988b73c6cc00bcb29ba2531-Abstract-Conference.html).
- **Information:** target model logits/energy and unlabeled examples.
- **Shift / class / risk:** entropy/energy-based TTA; classification performance and likelihood proxies.
- **Theorem/mechanism:** entropy minimization alone need not reduce energy or provide reliable likelihood; a combined objective is proposed.
- **Source retained / target observed:** target inputs/model outputs; source-trained model.
- **N-coverage:** N0/entropy-insufficiency adjacency.
- **Exact difference:** objective/energy analysis, not risk-sign identifiability.
- **Verdict:** `NO EXACT COLLISION; BROAD ENTROPY-INSUFFICIENCY MESSAGE IS OCCUPIED`.

## Authority reread A01 — Bar, Shaer, and Romano (2024)

- **Title / URL:** *Protected Test-Time Adaptation via Online Entropy Matching: A Betting Approach*, [arXiv](https://arxiv.org/abs/2408.07511).
- **Result:** online entropy matching/transport with betting-style control; the proved guarantees concern the online objective, while accuracy/no-harm under distribution shift is not a universal theorem.
- **Relation:** exact update ancestor for N0; no N1/N2 theorem.  The source paper itself leaves a theory gap for why entropy matching should improve accuracy.

## Authority reread A02 — Chandrasekaran et al. (2024)

- **Title / URL:** *Efficient Discrepancy Testing for Learning with Distribution Shift*, [official page](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f8238b414fce7d91fedb896253545300-Abstract-Conference.html).
- **Result:** efficient localized discrepancy tests under richer source-label/target-feature access.
- **Relation:** positive access-separation reference, not an entropy-marginal theorem; makes a generic “localized information is needed” story non-distinct.

