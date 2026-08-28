# PLM Four-Budget Program Search Log

Audit date and cutoff: `2026-08-14` (Asia/Shanghai).

Protocol hash: `F3332AB2775C03A7B34EDE00DEC527857D28C45DC27503DE15C02A90401E4E67`.

## Search conduct

All decision-relevant comparisons used primary arXiv HTML/PDF, OpenReview,
PMLR, JMLR, or retained primary PDFs. Search snippets were used only to route
retrieval. No non-hit is assigned novelty or priority value.

| Time/order | Query family or direct identifier | Portals | Primary results admitted | Disposition |
|---|---|---|---|---|
| 1 | exact identifiers `2606.06368`, `2607.21541`, `2512.17341`, `2507.02275` | arXiv | Gu--Yin--Cai--Fan v1; Gu/TAME v1; Jin--Syrgkanis v2; Jin--Mackey--Syrgkanis v3 | four controlling current-version records |
| 2 | exact theorem/full-text navigation: Appendix A.1, TAME Theorem 3.1/Corollary 3.2, JS Theorems 6.1/6.2/7.5, JMS Theorem 3.1 | arXiv HTML plus retained PDFs | all theorem statements and relevant proof sections | field-level comparison completed |
| 3 | `four budget`, `multi-budget`, `approximation and stochastic errors`, `capacity truncated`, `asymmetric product rate`, `product-rate lower bound` | arXiv | no additional native four-budget theorem; unrelated hits excluded | non-hits confer no credit |
| 4 | exact symbols/formulation synonyms for outcome/propensity approximation and stochastic errors | arXiv/web index | Gu/TAME records only among relevant hits | no additional theorem admitted |
| 5 | structure-agnostic black-box nuisance minimax; current/forward 2025--2026 | arXiv, OpenReview | Balakrishnan--Kennedy--Wasserman v2; Liu--Mukherjee--Robins v1; Bonvini et al. v2; van der Laan et al. v2; Yu et al. AISTATS 2026 | adjacent interface/functional results |
| 6 | OpenReview exact and synonym search for TAME/four-budget/structure-agnostic | OpenReview | NeurIPS 2025 record for JMS; AISTATS 2026 undersmoothing paper | no TAME or four-budget submission found; no priority inference |
| 7 | venue-specific search: COLT/PMLR and JMLR | PMLR, JMLR | Gu COLT 2025 open problem; Dukes--Vansteelandt--Whitney 2024 DR inference | motivation/adjacent inference, no matching minimax theorem |
| 8 | statistics-theory venue/formulation scan | arXiv and publisher indexes for AoS/Bernoulli/Biometrika-related terms | no decision-relevant native theorem beyond admitted sources | no non-hit credit |

## Current-version checks

- `2606.06368`: arXiv history contains v1 only, 4 June 2026.
- `2607.21541`: v1 only, 23 July 2026.
- `2512.17341`: v2, 5 January 2026, is current; title changed from v1.
- `2507.02275`: v3, 7 November 2025, is current; OpenReview record was
  last modified 21 April 2026.
- `2305.04116`: v2, 7 June 2025, is current and is marked to appear in
  *Statistical Science*.
- `2606.22391`: v1 only, 21 June 2026.
- `2405.08525`: v2, 12 December 2024, is current.
- `2411.02771`: v2, 27 June 2025, is current.

The two 2026 Gu arXiv records expose one PDF and one source archive each; no
separate public supplement or OpenReview submission was found. The arXiv
HTML/PDF contains the relevant Appendix A.1 and TAME theorem statements. The
source paper says its proofs are in supplemental material, but no separate
supplement is exposed on the public arXiv landing page; the controlling
comparison concerns the fully displayed Theorem A.1 statement.

## Primary full-text retention and checks

The previously retained primary PDFs were re-read at theorem level. Key
SHA-256 values are:

- Gu et al. v1: `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD`;
- TAME v1: `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446`;
- Jin--Syrgkanis v2: `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C`;
- Jin--Mackey--Syrgkanis v3: `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247`;
- Balakrishnan--Kennedy--Wasserman v2: `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400`;
- Liu--Mukherjee--Robins v1: `ECA77324100D6724B19C7C2CB1946ABAE822140460C3863BABCDAC6B2AC0240F`;
- Bonvini et al. v2: `8B3209C89FD5CEEE49A714BA52D6F0CDB2EA85C17E2552477037404097225D73`;
- van der Laan et al. v2: `B9AE8B991E476C5160F9B199DC73DACB0AFB1CDDEB120917F8A3FD3695AB7A67`.

PDF extraction initially failed because the Windows stdout codec could not
encode a mathematical glyph. A UTF-8 one-character reproduction passed, and
the same extraction then located the four controlling theorem statements on
the retained PDFs. This tool issue did not change source availability or any
mathematical verdict.

## Exclusions

Results on functional undersmoothing, calibrated asymptotic normality,
smoothness-augmented ATE, higher-order non-Gaussian moments, proportional
linear asymptotics, off-policy evaluation, and generic semiparametric
efficiency were screened but excluded from the closest matrix when they
changed the target, native access, loss, or model. They remain recorded in the
source ledger when useful for reviewer context.

