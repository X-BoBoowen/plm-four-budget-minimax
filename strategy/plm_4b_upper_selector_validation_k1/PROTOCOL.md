# PLM-4B Upper Selector Validation K1 Protocol

## Status and timing

- Phase: `PLM-4B-UPPER-SELECTOR-VALIDATION-K1 — INDEPENDENT VALIDATION OF CONSULTANT REPAIR`
- Protocol type: `POST-CONSULTATION INDEPENDENT VALIDATION PROTOCOL`
- Frozen at: `2026-08-27T14:59:04.2898375+08:00`
- Observation state at freeze: the consultant report had already been supplied and read. No pre-consultation `plm_4b_selector_threshold_k1` protocol was found by filename or content search. This protocol makes no pre-observation or independence-by-timing claim.
- Amendment rule: this file is immutable after hashing. Any necessary correction must be a separately named, append-only amendment recording the reason, time, and evidence already observed. Terminal gates may not be relaxed.

## Controlling evidence and protected inputs

The consultant report is non-authoritative external AI red-team evidence. The two supplied copies are byte-identical and have SHA-256
`9958C9097450E5088AEED0900D469C4A72924397F03355556CF39774395D7ECE`.

The following Candidate-C6-R1 inputs are read-only:

- `appendices/A_model_quantifiers.tex`: `198198D035157629F301FD55F0C19A149BA23B4E0B7894ADAB73BDD9D8B1400B`
- `appendices/B_upper_proof.tex`: `4E01DBE8CC7F5850BB7624FC8CF120177C71E825BBE1CECBF29C0380BAE47145`
- `appendices/I_assumptions_measurability.tex`: `FA76F7D2B26FE04BC9CDCBBE004643FA514A9BE4D744CFE921D2D29FCE7374F5`
- `main.tex`: `E2667812AF2A31DF996A4AC9178A5964F2618277B63EB6655C187E2FF6F719F9`
- Candidate-C6-R1 `main.pdf`: `F014C7046C22C57B60D625C11407DD8A6CA363C001B64D314F6164F3B86C7654`
- Master-R8-R1 `main.pdf`: `5C2418B3308DACB160CA872199724AEB7CEF4E7CAF16A1FF4C7A28C0B1B586AD`
- canonical `literature/references.bib`: `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37`

No Master, Candidate, proof asset, bibliography, or prior audit artifact may be edited in this phase.

## Validation objective

Independently determine whether the proposed four-part package jointly closes Appendix B without changing the theorem field:

1. separate proof-only comparator slack from selector tuning;
2. freeze a non-circular constant/tuning order;
3. prove the missing population-to-empirical norm transfers uniformly before fitted-index substitution;
4. define the zero-treatment-sample branch, raw estimators, clipping, selector, and fallback as one Borel rule.

Passing only a strict subset is insufficient.

## Evidence hierarchy

1. Exact source text and theorem quantifiers.
2. Symbolic derivation with explicit dependency order and all boundary cases.
3. Certified deterministic inequalities and exact finite checks.
4. Floating-point or randomized falsifier evidence, used only negatively or diagnostically.
5. Consultant statements, which carry no proof or human-audit credit.

Search non-hits and numerical non-failures never certify a claim.

## Fatal gates

- **G1 — Authority integrity:** any unexplained protected-artifact drift forces Terminal C.
- **G2 — Estimator definedness:** comparator slack, tuning constants, zero-sample branch, raw/clipped outputs, selector, and fallback must define one Borel fixed-`Gamma` rule.
- **G3 — Acyclic constants:** all estimator tuning is frozen before data, budgets, pair, and law; no downstream proof constant may change it.
- **G4 — Uniform empirical events:** all fitted differences must be covered by countable-class events fixed before the fitted index is substituted; deterministic comparator events must survive the zero-slack limit.
- **G5 — Full O/R replay:** B.12--B.30 must remain valid for all `n>=1`, zero budgets, cap-active/inactive/equality cases, and all fixed legal `rho`.
- **G6 — Fallback/Q1:** unsafe-cell fallback, ties, public-information restrictions, and fixed-`Gamma` competitor ordering must hold without hidden learner information.
- **G7 — Theorem-field preservation:** any required change to the stated model, assumptions, quantifiers, learner access, or headline rate forces Terminal C.

## Pre-registered attacks

- all-zero-budget law under the old overloaded `eta`;
- insufficiency of `K_d=8`;
- a backward `C_rad` dependency;
- non-uniform empirical square-process substitution;
- cap equality and active-cap envelopes;
- `T_{1:n}=0` probability and expectation absorption;
- raw-versus-clipped tail mismatches;
- hidden access to population comparators, nuisances, or the law.

## Legal terminal decisions

1. `TERMINAL A — JOINT SELECTOR/EMPIRICAL-NORM REPAIR CERTIFIED; BOUNDED INTEGRATION MAY BE REQUESTED`
2. `TERMINAL B — CONSULTANT REPAIR INCOMPLETE; UPPER THEOREM REMAINS OPEN`
3. `TERMINAL C — REPAIR REQUIRES THEOREM-FIELD CHANGE; HALT FOR PI`

Terminal A requires every gate above. It authorizes only a future request for bounded integration. It does not authorize paper edits, a new Master/Candidate, reviewer execution, submission, upload, or a percentage increase.

## Formal state

Throughout this validation the controlling percentage is:

`90% — FULL SAME-PAIR DRAFT EXISTS; SELECTOR AND EMPIRICAL-NORM REPAIR PENDING`

