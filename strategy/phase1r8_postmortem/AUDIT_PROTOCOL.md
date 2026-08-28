# Phase 1R8 Postmortem Audit Protocol

- Protocol status: `FROZEN — PRE-OBSERVATION`
- Freeze time: `2026-08-09T22:21:43+08:00`
- Authorized action: `EXECUTE PHASE 1R8 POSTMORTEM — FAILURE ATTRIBUTION AND PIPELINE CALIBRATION AUDIT`
- Preserved terminal state: `PHASE 1R8 INTAKE COMPLETE — NO LEGAL PROBE-ELIGIBILITY CANDIDATE`
- PI closure: `ACCEPT AND CLOSE PHASE 1R8 WITH ZERO PORTFOLIO — ZERO SCIENTIFIC CREDIT`

## 1. Authority and prohibitions

This is a read-only-scientific-state process audit. It may read the frozen local record, attribute process failures, compare the four fixed governance policies, recommend the minimum process-design action, and update only the authorized governance/state files.

It may not use the network; inspect literature outside the frozen Round-8 record; modify `literature/references.bib`; formulate or alter an Object, uncertainty, theorem, lemma, falsifier, proof, counterexample, probe, solver, experiment, novelty claim, or ICLR-floor judgment; modify S3-P2 or Phase 1R8 design; start Round 9; or revive, repair, replace, rewrite, or resubmit any historical record. In particular, it may not repair R8-O06, create another child for any R8 parent, or interpret the death of a selected child as scientific exhaustion of its parent.

Only these new files are authorized:

- `strategy/phase1r8_postmortem/AUDIT_PROTOCOL.md`
- `strategy/phase1r8_postmortem/FAILURE_ATTRIBUTION_MATRIX.md`
- `strategy/phase1r8_postmortem/GATE_TIMING_AUDIT.md`
- `strategy/phase1r8_postmortem/SOURCE_DEPTH_AUDIT.md`
- `strategy/phase1r8_postmortem/UNCERTAINTY_GENERATION_AUDIT.md`
- `strategy/phase1r8_postmortem/STRATEGY_OPTIONS.md`
- `strategy/phase1r8_postmortem/FINAL_RECOMMENDATION.md`
- `review/PHASE1R8_POSTMORTEM_RED_TEAM.md`

Only `DECISION_LOG.md` and `PROJECT_STATE.md` may be updated. `PROJECT_STATE.md` must be the last modified project file; every check after it must be read-only.

## 2. Frozen authoritative inputs and SHA-256

All hashes were recomputed locally before any object-level attribution or strategy judgment. They match the terminal Phase 1R8 record; no authority/hash mismatch was observed.

| Authority input | SHA-256 |
|---|---|
| PI postmortem instruction attachment | `CFFD505F01D797FEAA4E1F31517FA838777F1CA246FF87705C5B485BB544ADD7` |
| `strategy/S3_P2_AMENDMENT.md` | `4714CEF1D3DDCBBD4369C4FD5D7A3087F14709B7E65E6BA7568178DBE8722CEF` |
| `strategy/phase1r8_design/DESIGN_PROTOCOL.md` | `11765CB47E5A610DE2C4324B454E84DBB426EFA4908181C1C95C6FA71C07B25A` |
| `strategy/phase1r8_design/OBJECT_CARD_SCHEMA.md` | `6C7E3B1EBDE95E71177490BBFEE41FAC1FDF3FDFCC183922974BFB9B0908CF3B` |
| `strategy/phase1r8_design/UNCERTAINTY_CARD_SCHEMA.md` | `C7122D4E09CEA46A7A7C153430B946C006B1E8A8808DB779C6992398B012A2C7` |
| `strategy/phase1r8_design/ELIGIBILITY_AUDIT_SPEC.md` | `F7FFB984E2E76FD7E11E7398BFB059F982B3C0E2A0C01FDF4E268CCEC3910CBE` |
| `strategy/phase1r8_design/PORTFOLIO_BUDGET.md` | `33EF91B3A70799199D05DC3C86D10CE82CECAB6D1652673C254740B2DDBD2337` |
| `strategy/phase1r8_design/HARD_SOFT_POSTSIGNAL_GATES.md` | `49C0644A060ED94B525B13BB47DA3E7E38804E5BACC187A5B0EDC4C51893A903` |
| `strategy/phase1r8_design/FINAL_DESIGN_RECOMMENDATION.md` | `5C8F74A40D61F2FB6CA4C5516D8E1D51CF0A4199B4802262F42240E878C65B3A` |
| `strategy/phase1r8/EXECUTION_PROTOCOL.md` | `0C6414B75B7D2759B19E45CE62843E02809F2E6F1F55E13EE8C161F56633F9CC` |
| `strategy/phase1r8/HISTORICAL_EXCLUSION_MANIFEST.md` | `F56DC0EB01A091E33F5F28CEFBD06A6155AC455A1C11D6E7C328E2E1D2E9AF95` |
| `strategy/phase1r8/DOMAIN_SAMPLING_FRAME.md` | `129397E110B8A50AD205D8AE83D6D709F141EA8654186197EF2FBF513E41DB67` |
| `literature/round8/SEARCH_LOG.md` | `A4EE0844802D15D0B7F97E931C2B2EE0D4D141DE2A6223A420E0958D7536415F` |
| `literature/round8/SOURCE_LEDGER.md` | `80FB5AA102F2E09E1878255E276A30E9BB6E4267B180242FFE2F4F53C9798436` |
| `literature/round8/CLOSEST_THEOREM_SCREEN.md` | `21112F1602B25595675F53E9B2C66290F643BE1DF1E05828E05888C5278A7A8E` |
| `strategy/phase1r8/OBJECT_FREEZE_MANIFEST.md` | `5C9AE2C04AF834A8F3F34FF71EB879F7DB7DFBE7188B2FE0CDE3A90DD724FCDA` |
| `strategy/phase1r8/OBJECT_LEDGER.md` | `9A97DFC7B36FA33F549D58F3F5E3B2D8C05A13108B0681606F70A015FD036A37` |
| `strategy/phase1r8/UNCERTAINTY_FREEZE_MANIFEST.md` | `40109B81FA4DA93F3B26A257801B4EE36BA0B9D104FBBCA8C28AA6F4D1B3862B` |
| `strategy/phase1r8/UNCERTAINTY_LEDGER.md` | `596FA0301C9577F4B90819B69281CFEA212617A5C73484783C49B4017397644B` |
| `strategy/phase1r8/eligibility/R8-E06/ELIGIBILITY_AUDIT.md` | `6994F5CB217060CB3B2FCA49B5E3D1E648FC66B059129B626C3C062C9FF2AE2F` |
| `strategy/phase1r8/ELIGIBILITY_BOARD.md` | `D265046537FE8489070D82C5290F7A862657E1DCF72D00EADA30E9A326C4307C` |
| `strategy/phase1r8/PORTFOLIO_DECISION.md` | `2D86A4C95224A3E1AE64C72D47A7D9A21BF3CB05DB9845D2BF25A03FEF512E30` |
| `review/PHASE1R8_EXECUTION_RED_TEAM.md` | `D0D43CA42F0567FD5DE6F293B32BD0E5781A5A5F2F604E2A2F6DDAC112E59F71` |
| `DECISION_LOG.md` at freeze | `B2086B73C3FC62479E87FB2CC50A43A402CA8480FF2F29129298D4535B121605` |
| `PROJECT_STATE.md` at freeze | `0CD3518C10EA4189B9F550C33FE5E0A008643F4997E673B519A3D0472AD8DF2F` |

The individual Object and uncertainty card hashes are governed by their frozen manifests and must also be rechecked during read-only verification. Any unexplained mismatch in a terminal file, freeze manifest, S3-P2 authority, or Phase 1R8 design authority terminates the audit as `PHASE 1R8 POSTMORTEM BLOCKED — AUTHORITY/HASH MISMATCH`.

## 3. Observation state at freeze

Observed before this protocol: the complete, already-frozen Phase 1R8 source, Object, uncertainty, eligibility, red-team, null-portfolio, decision-log, and project-state record; the PI closure and postmortem authorization; and the hashes above. No postmortem object-level attribution, gate-timing conclusion, counterfactual policy judgment, or terminal recommendation had been written or adopted at freeze. No probe result, new source, new scientific object, or alternative child will be observed or generated in this audit.

## 4. Fixed audit questions

1. Was Phase 1R8 validly executed and is its zero portfolio correctly closed?
2. For each of the seven source-to-Object chains and six selected uncertainty chains, what is the earliest attributable failure, at which layer, and at which pass was it first decidable from then-available evidence?
3. Which records yield narrow scientific-negative information, and which yield only process or extraction information?
4. Did source depth support native-problem admission and high-quality uncertainty extraction, without inferring from unavailable evidence?
5. Did exactness, standardness, local-outcome floor, source-native falsifier, theorem-drift, centrality, and certificate-completeness checks occur at the right layer and time?
6. Did the one-parent/one-selected-child rule prevent Goodhart at an avoidable false-negative cost?
7. Which of P0–P3 is justified under the fixed lexicographic order, at which governance layer, without changing scientific state?

## 5. Fixed failure taxonomy

Every audited chain receives exactly one primary label from this closed set; one secondary label is permitted, and `mixed` is forbidden:

- `LEGITIMATE SCIENTIFIC NULL`
- `SOURCE-EVIDENCE DEFICIT`
- `OBJECT-SCHEMA MISADMISSION`
- `OBJECT TOO BROAD FOR ONE-SHOT EXTRACTION`
- `UNCERTAINTY-SELECTION FAILURE`
- `STANDARDNESS PREDICTABLE EARLIER`
- `CENTRALITY PREDICTABLE EARLIER`
- `ELIGIBILITY DEFECT PREDICTABLE EARLIER`
- `BUDGET-INDUCED INCONCLUSIVE`
- `CORRECT LATE DISCOVERY — NOT EARLIER DECIDABLE`

Attribution must separately identify parent-level, chosen-child-level, and execution-level scope. A local child result may not be silently promoted to parent-level exhaustion.

## 6. Fixed strategy candidate set

- **P0 — REPEAT S3-P2 INTAKE UNCHANGED:** repeat Phase 1R8 unchanged on new domains.
- **P1 — PATCHED BREADTH-FIRST INTAKE:** preserve multi-domain source-first intake; strengthen Pass-2 exact-object fields; before selecting the unique child, create a hard-capped, simultaneously frozen uncertainty slate and apply preregistered centrality, nonstandardness, two-sided-cap, and decision-value rules; no post-selection replacement and no theorem/paper story.
- **P2 — SINGLE-DOMAIN DEEP NATIVE-OBJECT IMMERSION:** on one new historically independent domain, deepen theorem lineage, empirical contradiction, and native-interface study before admitting a small Object set.
- **P3 — NULL / STOP ACTIVE DISCOVERY:** maintain the empty portfolio until external evidence or a new PI objective.

No fifth policy may be added after attribution results are observed.

## 7. Fixed lexicographic selection criteria

Policies will be compared in this exact order, without numerical averaging, survivor counts, sunk-cost arguments, or a presumption against the null:

1. avoid false scientific positives;
2. avoid converting poor child selection into parent exhaustion;
3. chance of decision-changing mathematical signal;
4. resistance to historical reopening and theorem drift;
5. fidelity to source/Object/uncertainty layers;
6. bounded investment;
7. auditability;
8. low-compute fit;
9. expected ICLR-level research value;
10. null option.

## 8. Counterfactual evidence rules

- Counterfactual claims may use only fields and facts recorded before the relevant decision. Later outcomes may identify where to inspect but may not manufacture earlier knowledge.
- `Could have been checked earlier` requires that all information needed for the check already existed at that pass; it does not mean the result was scientifically known.
- An ungenerated alternative child is not evidence that a better child existed, that a parent was falsely killed, or that a portfolio survivor was missed.
- A frozen search cap, non-hit, inaccessible source, or absent certificate may support only the precise process conclusion licensed by the record.
- If the frozen record is insufficient, the required result is `UNRESOLVED FROM FROZEN RECORD — NO INFERENCE`.
- Earlier gates are recommended only when their false-negative cost and correct layer are explicitly audited.

## 9. Scientific-state lock and no-revival rule

All R8 and historical dispositions remain unchanged. R8-O03, R8-U01/U02/U04/U05/U07, and R8-E06 remain closed; R8-O01/O02/O04/O05/O06/O07 and every descendant remain non-active and non-eligible. There is no active Object, uncertainty, probe, theorem, Idea, Program, or paper. Process attribution conveys zero novelty, proof, counterexample, paper-floor, or scientific-reclassification credit.

## 10. Terminal states

If authority fails: `PHASE 1R8 POSTMORTEM BLOCKED — AUTHORITY/HASH MISMATCH`.

Otherwise exactly one recommendation may be adopted:

- `ADOPT P0 — REPEAT UNCHANGED INTAKE`
- `PROPOSE P1 — PATCHED BREADTH-FIRST INTAKE DESIGN`
- `PROPOSE P2 — SINGLE-DOMAIN DEEP-IMMERSION DESIGN`
- `ADOPT P3 — STOP ACTIVE DISCOVERY`
- `POSTMORTEM INCONCLUSIVE — NULL REMAINS`

P1 or P2 requests only PI approval to design that workflow. It does not authorize literature search, scientific generation, probe work, protocol modification, or execution.

## 11. Amendment rule

This protocol is append-only after freeze. Any correction must be an explicit dated amendment stating the reason, whether object-level attribution or strategy results had been observed, and whether the correction changes any gate, taxonomy, policy, criterion, or terminal state. Outcome-responsive relaxation is forbidden.
