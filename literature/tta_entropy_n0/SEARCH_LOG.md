# TTA-ENTROPY-N0 Bounded Search Log

**Search date:** `2026-08-11`  
**Nature:** theorem-level collision audit, not source intake  
**Status:** `CLOSED WITHIN FROZEN BUDGET`

## Query families executed

The audit used the frozen families: `entropy shift accuracy estimation`,
`confidence marginal target risk`, `unsupervised performance prediction
impossibility`, `test-time adaptation no harm`, `safe TTA theorem`, `unlabeled
risk estimation covariate shift`, `calibration insufficient under covariate
shift`, `observationally equivalent domain adaptation`, `entropy minimization
failure`, `shift detection does not imply adaptation`, `target accuracy from
predictions`, and `model selection without target labels`.  Formulation
synonyms added only routing terms such as `identifiability`, `harmful shift`,
`testable learning`, `localized discrepancy`, `collapse`, and `confidence
threshold`; they did not alter the frozen claim.

Search was restricted to author manuscripts or official PMLR, OpenReview,
ICLR, NeurIPS, Google Research, and arXiv primary pages/full texts.  Secondary
pages were used only to route to a primary text.

## Successful new independent primary full texts: 12 / 14

1. Ben-David, Lu, Luu, and Pál (2010), *Impossibility Theorems for Domain Adaptation*.
2. Garg, Balakrishnan, Lipton, Neyshabur, and Sedghi (2022), *Leveraging Unlabeled Data to Predict Out-of-Distribution Performance*.
3. Gulrajani and Hashimoto (2022), *Identifiability Conditions for Domain Adaptation*.
4. Schirmer, Jazbec, Naesseth, and Nalisnick (2025), *Monitoring Risks in Test-Time Adaptation*.
5. Klivans, Stavropoulos, and Vasilyan (2024), *Testable Learning with Distribution Shift*.
6. Zhao, Liu, Alahi, and Lin (2023), *On Pitfalls of Test-Time Adaptation*.
7. Park, Bastani, Weimer, and Lee (2020), *Calibrated Prediction with Covariate Shift via Unsupervised Domain Adaptation*.
8. You, Wang, Long, and Jordan (2019), *Towards Accurate Model Selection in Deep Unsupervised Domain Adaptation*.
9. Amoukou, Bewley, Mishra, Lecue, Magazzeni, and Veloso (2024), *Sequential Harmful Shift Detection Without Labels*.
10. Deng, Suh, Gould, and Zheng (2023), *Confidence and Dispersity Speak*.
11. Press, Schneider, Kümmerer, and Bethge (2023), *RDumb*.
12. Park, Won, Ro, and Kim (2025), *Rethinking Entropy in Test-Time Adaptation*.

The complete fields and theorem comparisons are in `SOURCE_LEDGER.md`.
Full-text status means the paper body, theorem/proposition, or primary
conference PDF was opened and inspected; it does not mean every cited ancestor
was newly opened.

## Authority full texts reread, not charged as new: 2

- Bar, Shaer, and Romano (2024), *Protected Test-Time Adaptation via Online Entropy Matching* (`R4-FT14`).
- Chandrasekaran et al. (2024), *Efficient Discrepancy Testing for Learning with Distribution Shift* (`R4-FT15`).

## Failed endpoint attempts: 8 / 24

| paper | endpoint attempt | failure | later evidence path |
|---|---|---|---|
| Garg et al. 2022 | OpenReview forum | access challenge | arXiv primary PDF succeeded |
| Garg et al. 2022 | OpenReview PDF | access challenge | arXiv primary PDF succeeded |
| Bar et al. 2024 | OpenReview forum | access challenge | author arXiv PDF succeeded |
| Dong et al. 2026 TTA work | PMLR PDF | retrieval/internal failure | official HTML inspected only; not counted as full text |
| Dong et al. 2026 TTA work | raw-host PDF | unsupported/retrieval failure | no successful full text; excluded from ledger |
| Mishra and Liu 2025 ODD work | raw-host PDF | retrieval/internal failure | official page inspected only; not counted |
| Press et al. 2023 | NeurIPS PDF endpoint A | retrieval/internal failure | official conference PDF endpoint B succeeded |
| Press et al. 2023 | NeurIPS PDF endpoint B initial render | response-size failure | indexed primary PDF text subsequently succeeded |

No paper exceeded three endpoint attempts.  Failed endpoints were not counted
as evidence and did not consume the successful-full-text budget.

## Coverage closure

The twelve successes plus the two authority rereads cover all ten frozen
lineages: DA impossibility; unlabeled risk estimation; confidence prediction;
covariate-shift calibration; entropy failure/collapse; safe TTA; harmful-shift
detection; unlabeled model selection; localized testing; and FT14/FT15
ancestors/forward neighbors.  The audit stopped after the controlling
equivalent-collision evidence was confirmed; the two unused full-text slots
were not spent to manufacture novelty.

