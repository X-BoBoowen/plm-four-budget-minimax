# SR-1 Search Log

**Cutoff:** `2026-08-10`  
**Frozen frame:** `strategy/scientific_reboot_sr1/QUERY_FRAME.md`  
**Rule:** search results routed to primary full text; snippets and secondary pages
were never used as candidate evidence.

## Frozen Q1--Q3 executions

All 21 frozen semantic queries were executed. The literal strings are reproduced
below; punctuation and quoted phrases were unchanged.

| Query ID | Literal query | Outcome |
|---|---|---|
| S1-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (attention OR transformer OR "in-context learning" OR "foundation model") theory` | No qualifying primary statement survived lead screening. |
| S1-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (attention OR transformer OR "in-context learning")` | No qualifying primary statement survived lead screening. |
| S1-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (attention OR transformer OR "in-context learning")` | No qualifying primary statement survived lead screening. |
| S2-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") ("representation learning" OR "feature learning" OR generalization OR scaling OR "implicit bias") theory` | Routed to SRC-001 and produced XOP-001/XOP-002. |
| S2-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") ("feature learning" OR generalization OR scaling OR "implicit bias")` | SRC-004 was inspected; its apparent optimization question was answered in the same text. |
| S2-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") ("representation learning" OR "feature learning" OR generalization OR scaling)` | SRC-001/SRC-002 routed; no additional record after the S2 record cap. |
| S3-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") ("optimization dynamics" OR Adam OR adaptive OR "low precision" OR "finite precision" OR distributed) learning` | No qualifying primary statement survived lead screening. |
| S3-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (optimization OR Adam OR adaptive OR "low precision" OR distributed)` | No qualifying primary statement survived lead screening. |
| S3-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (optimization OR Adam OR "low precision" OR distributed)` | No qualifying primary statement survived lead screening. |
| S4-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (diffusion OR "flow matching" OR "score model" OR "energy-based model") theory` | No qualifying primary statement survived lead screening. |
| S4-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (diffusion OR "flow matching" OR "score model" OR "energy-based model")` | No qualifying primary statement survived lead screening. |
| S4-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (diffusion OR "flow matching" OR "score model" OR "energy-based model")` | Routed to SRC-003; the broad gap was the paper's own resolved target. |
| S5-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") ("reinforcement learning" OR "online learning" OR bandit OR "game learning") theory` | No qualifying primary statement survived lead screening. |
| S5-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") ("reinforcement learning" OR "online learning" OR bandit OR "game learning")` | No qualifying primary statement survived lead screening. |
| S5-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") ("reinforcement learning" OR "online learning" OR bandit OR "game learning")` | Routed to SRC-002 and produced XOP-003. |
| S6-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (robustness OR calibration OR uncertainty OR "distribution shift") learning theory` | No qualifying primary statement survived lead screening. |
| S6-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (robustness OR calibration OR uncertainty OR "distribution shift")` | First call hung; identical query rerun once and completed. No qualifying primary statement. |
| S6-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (robustness OR calibration OR uncertainty OR "distribution shift")` | First call hung; identical query rerun once and completed. No qualifying primary statement. |
| S7-Q1 | `("open problem" OR "remains open" OR "unresolved question" OR "we leave" "open") (privacy OR unlearning OR "continual learning" OR "data attribution" OR "model editing") theory` | First call hung; identical query rerun once and completed. No qualifying primary statement. |
| S7-Q2 | `("matching lower bound" OR "tightness remains unknown" OR "remove assumption" OR "characterization is unknown" OR "necessary condition" OR "sufficient condition") (privacy OR unlearning OR "continual learning" OR "data attribution" OR "model editing")` | First call hung; identical query rerun once and completed. No qualifying primary statement. |
| S7-Q3 | `("not explained by theory" OR "theoretical understanding remains limited" OR "cannot distinguish" OR "phase transition" OR "observed empirically but" OR "fundamental limit") (privacy OR unlearning OR "continual learning" OR "data attribution" OR "model editing")` | No qualifying primary statement survived lead screening. |

The four affected calls were part of one client batch. The batch was terminated
after a technical hang and each identical semantic query was rerun once under
the preregistered technical-rerun rule. No query was broadened or substituted.

## Candidate-specific Q4 executions

### XOP-001

1. `"When Does LeJEPA Learn a World Model?" Klindt ("open problem" OR "remains open" OR resolved OR solution)`
2. `"LeJEPA" "encoder output dimension" theorem ("upper bound" OR "lower bound" OR characterization)`
3. `"m<n" "m>n" "Gaussianity constraint" (ICLR OR NeurIPS OR ICML OR COLT OR AISTATS OR ALT OR TMLR OR JMLR OR arXiv)`

Result: source mirrors and adjacent representation-learning work were found,
but no field-matched resolving theorem. This is a qualified non-resolution
finding, not novelty evidence.

### XOP-002

1. `"When Does LeJEPA Learn a World Model?" Klindt ("open problem" OR "remains open" OR resolved OR solution)`
2. `"LeJEPA" "non-Gaussian" "first harmonics" theorem ("upper bound" OR "lower bound" OR characterization)`
3. `"identifiability up to orthogonal rotation" "shared monotonic" (ICLR OR NeurIPS OR ICML OR COLT OR AISTATS OR ALT OR TMLR OR JMLR OR arXiv)`

Result: no field-matched later resolution was located. The item nevertheless
failed E6 independently.

## Coverage and stop accounting

| Stratum | Successful frozen queries | Primary identities opened | Preliminary records | Stop basis |
|---|---:|---:|---:|---|
| S1 | 3 | 0 | 0 | all leads resolved as secondary, duplicate, or E1-failing |
| S2 | 3 | 2 | 2 | two-record cap reached |
| S3 | 3 | 0 | 0 | all leads resolved as secondary, duplicate, or E1-failing |
| S4 | 3 | 1 | 0 | primary gap was resolved by the same paper |
| S5 | 3 | 1 | 1 | all remaining leads resolved |
| S6 | 3 | 0 | 0 | all leads resolved after technical reruns |
| S7 | 3 | 0 | 0 | all leads resolved after technical reruns |
| **Total** | **21** | **4** | **3** | within 56/14 hard caps |

This is bounded search coverage, not evidence that other open problems do not
exist.
