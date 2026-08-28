# SR-1 Frozen Query Frame

**Freeze time:** `2026-08-10T14:48:46.8337203+08:00`  
**Cutoff:** `2026-08-10`  
**Execution rule:** execute Q1–Q3 once for each stratum. Q4 is instantiated only
for an admitted preliminary problem and may not change its formulation.

The strings below are literal semantic queries. Search-client punctuation or
URL encoding is clerical and must preserve all quoted phrases and topic terms.

## S1 — Attention / Transformer / ICL / foundation-model theory

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (attention OR transformer OR "in-context learning" OR "foundation model") theory`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (attention OR transformer OR "in-context learning")`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (attention OR transformer OR "in-context learning")`

## S2 — Representation / feature learning / generalization / scaling / implicit bias

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") ("representation learning" OR "feature learning" OR generalization OR scaling OR "implicit bias") theory`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") ("feature learning" OR generalization OR scaling OR "implicit bias")`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") ("representation learning" OR "feature learning" OR generalization OR scaling)`

## S3 — Optimization / adaptive / finite precision / distributed

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") ("optimization dynamics" OR Adam OR adaptive OR "low precision" OR "finite precision" OR distributed) learning`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (optimization OR Adam OR adaptive OR "low precision" OR distributed)`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (optimization OR Adam OR "low precision" OR distributed)`

## S4 — Diffusion / flow matching / score / energy-based models

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (diffusion OR "flow matching" OR "score model" OR "energy-based model") theory`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (diffusion OR "flow matching" OR "score model" OR "energy-based model")`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (diffusion OR "flow matching" OR "score model" OR "energy-based model")`

## S5 — RL / online learning / bandits / game learning

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") ("reinforcement learning" OR "online learning" OR bandit OR "game learning") theory`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") ("reinforcement learning" OR "online learning" OR bandit OR "game learning")`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") ("reinforcement learning" OR "online learning" OR bandit OR "game learning")`

## S6 — Robustness / calibration / uncertainty / distribution shift

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (robustness OR calibration OR uncertainty OR "distribution shift") learning theory`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (robustness OR calibration OR uncertainty OR "distribution shift")`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (robustness OR calibration OR uncertainty OR "distribution shift")`

## S7 — Privacy / unlearning / continual / attribution / model editing

- Q1: `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (privacy OR unlearning OR "continual learning" OR "data attribution" OR "model editing") theory`
- Q2: `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (privacy OR unlearning OR "continual learning" OR "data attribution" OR "model editing")`
- Q3: `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (privacy OR unlearning OR "continual learning" OR "data attribution" OR "model editing")`

## Q4 — Candidate-specific resolution/collision templates

For a fixed candidate with source title `T`, author surname `A`, exact object
`O`, and exact gap `G`, instantiate at most these three strings:

1. `"T" A ("open problem" OR "remains open" OR resolved OR solution)`
2. `"O" theorem ("upper bound" OR "lower bound" OR characterization)`
3. `"G" (ICLR OR NeurIPS OR ICML OR COLT OR AISTATS OR ALT OR TMLR OR JMLR OR arXiv)`

The audit must separately inspect later source versions, author follow-ups, and
citing papers when available. Q4 is a collision probe, not a generator.

## Source routes

Priority order: official venue/proceedings or OpenReview; PMLR/JMLR/TMLR/ALT;
author/arXiv primary manuscript. Search-engine results and citation indexes are
routing aids only. No source prestige enters selection.

