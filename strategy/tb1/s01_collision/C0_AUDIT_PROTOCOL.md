# TB1-S01-C0 Frozen Audit Protocol

**Phase:** `TB1-S01-C0 — CRITICAL-ADAM THEOREM-LINEAGE COLLISION AND SOURCE-SEMANTICS AUDIT`  
**PI decision:** `ACCEPT AND CLOSE TB-1 INTAKE EXECUTION — DEFER PROOF-PROBE DESIGN PENDING TB1-S01-C0 AUDIT`  
**Semantic freeze time:** `2026-08-11T12:54:04.3284103+08:00`  
**Observation state:** no C0 external query executed; no C0-new external full
text opened; only TB-1 evidence already recorded before this phase is known.  
**Canonical protocol SHA-256:** `12448A1349766ABAE5310FC8D27C241DADCD6E0E049B53DBE9FEDB20CCA5C05D`  
**Canonicalization rule:** replace the 64-hex value following
`Canonical protocol SHA-256:` by the literal `<SELF_HASH>`, encode the entire
file as UTF-8 without BOM, then compute SHA-256. The final file byte hash is
recorded separately in `DECISION_LOG.md` before the first C0 query.  
**Status:** `FROZEN BEFORE C0 SOURCE OBSERVATION — NO RESULT-DRIVEN AMENDMENT`

## 1. Audit questions

The audit decides, without proving or falsifying the extension:

1. whether the frozen source theorem and Adam interface were transcribed
   correctly;
2. exactly where and why `rho<2` enters the source proof;
3. whether `rho=2` is a well-posed, nonempty, natural specialization under all
   other frozen assumptions and hyperparameter quantifiers;
4. whether a primary theorem already covers, is equivalent to, or directly
   resolves that specialization;
5. whether the remaining positive/negative boundary is Adam-specific,
   single-bridge, and capable of meeting the ICLR theory floor;
6. whether a separately authorized proof-probe *design* is warranted.

Absence of a found collision is not novelty evidence. A proof technique that
fails at `rho=2` does not imply the theorem is false or open.

## 2. Frozen search terms and formulations

Execution order is `Q01`--`Q24`. Exact-title queries may use venue/author
filters without changing visible terms. A syntax failure permits one retry
with quotation marks removed; no synonym or replacement is allowed.

1. `"Convergence of Adam Under Relaxed Assumptions"`
2. `"On Convergence of Adam for Stochastic Optimization under Relaxed Assumptions"`
3. `"Convergence Guarantees for RMSProp and Adam in Generalized-smooth Non-convex Optimization with Affine Noise Variance"`
4. `"Adam Exploits l_infinity-geometry of Loss Landscape via Coordinate-wise Adaptivity"`
5. `"Nonlinearly Preconditioned Gradient Methods under Generalized Smoothness"`
6. `"Adaptive Gradient Normalization and Independent Sampling for (Stochastic) Generalized-Smooth Optimization"`
7. `"Convergence of Steepest Descent and Adam under Non-Uniform Smoothness"`
8. `"Convex and Non-convex Optimization Under Generalized Smoothness"`
9. `Adam "generalized smoothness" "rho=2"`
10. `Adam "critical exponent" smoothness convergence`
11. `Adam "non-uniform smoothness" convergence`
12. `Adam "gradient-dependent smoothness" convergence`
13. `Adam "Hessian growth" convergence`
14. `Adam "(L0,L1)-smoothness"`
15. `Adam "(L0,L1,q)-smoothness"`
16. `Adam "coordinate-wise generalized smoothness"`
17. `RMSProp "generalized smoothness" convergence`
18. `"adaptive normalization" "generalized smoothness"`
19. `"relaxed smoothness" Adam convergence`
20. `"rho=2" Adam convergence`
21. `"Convergence of Adam Under Relaxed Assumptions" citations`
22. `"10.52202/075280-2272" citations`
23. `"a3cc50126338b175e56bb3cad134db0b" Adam`
24. `"Convergence of Adam Under Relaxed Assumptions" 2025 2026`

Allowed synonym coverage is exactly the visible union above:
`generalized smoothness`, `relaxed smoothness`, `non-uniform smoothness`,
`gradient-dependent smoothness`, `Hessian growth`, `(L0,L1)-smoothness`,
`(L0,L1,q)-smoothness`, `coordinate-wise generalized smoothness`, `Adam`,
`RMSProp`, `adaptive normalization`, `critical exponent`, and `rho=2`.

Allowed discovery/verification endpoints are official arXiv, OpenReview,
NeurIPS, ICML/PMLR, ICLR, COLT/PMLR, TMLR, JMLR pages plus Crossref,
Semantic Scholar, OpenAlex, DBLP, and author-hosted exact versions. Search
engine snippets are locators only.

## 3. Mandatory source list

The latest version and appendix must be inspected where available:

1. Li, Rakhlin, Jadbabaie, *Convergence of Adam Under Relaxed Assumptions*,
   NeurIPS 2023.
2. Hong, Lin, *On Convergence of Adam for Stochastic Optimization under
   Relaxed Assumptions*, arXiv:2402.03982.
3. Zhang, Zhou, Zou, *Convergence Guarantees for RMSProp and Adam in
   Generalized-smooth Non-convex Optimization with Affine Noise Variance*,
   arXiv:2404.01436 / TMLR 2025.
4. Xie, Mohamadi, Li, *Adam Exploits ell-infinity-geometry of Loss Landscape
   via Coordinate-wise Adaptivity*, ICLR 2025, OpenReview `PUnD86UEK5`.
5. Oikonomidis, Quan, Laude, Patrinos, *Nonlinearly Preconditioned Gradient
   Methods under Generalized Smoothness*, ICML 2025.
6. Tripp, Sun, Zou, Zhou, *Adaptive Gradient Normalization and Independent
   Sampling for (Stochastic) Generalized-Smooth Optimization*, TMLR 2025.
7. Vaswani, Sun, Babanezhad, *Convergence of Steepest Descent and Adam under
   Non-Uniform Smoothness*, arXiv:2605.30648.
8. The exact primary source behind TB-1's stated GD/SGD `rho=2` critical
   result; provisional identity Li, Qian, Tian, Rakhlin, Jadbabaie, *Convex and
   Non-convex Optimization Under Generalized Smoothness*, NeurIPS 2023, to be
   verified rather than presumed.

Backward sources are retained only when the original paper cites them for the
smoothness definition, Adam divergence/convergence, or proof mechanism.
Forward sources are retained only when a citation endpoint or exact-term query
shows theorem-level overlap with the frozen boundary.

## 4. Frozen budgets

Budgets are maxima, never quotas.

| Resource | Cap |
|---|---:|
| Exact queries | `24` |
| Citation/metadata API calls | `16` |
| Unique title/abstract leads retained | `32` |
| External primary full texts opened | `24` |
| Mandatory-source full texts | `8` within the total |
| Backward-lineage full texts | `5` within the total |
| Forward/current full texts | `8` within the total |
| Additional exact critical-GD source | `1` within the total |
| Material neighbors in theorem matrix | `12` |
| Proof/probe/counterexample/symbolic/solver/experiment execution | `0` |

Landing pages and metadata records do not count as full texts. A PDF/HTML
paper body or appendix counts once per version lineage. Failed access consumes
the attempted slot and cannot create replacement budget.

## 5. Frozen theorem-comparison fields

Every material neighbor is compared on exactly these fields:

1. exact smoothness definition (formula and quantifiers);
2. exponent parameterization and map to source `rho`;
3. global/local/coordinate-wise status;
4. norm and dimension dependence;
5. objective class and lower-boundedness;
6. oracle/noise model;
7. exact optimizer, momentum, bias correction, denominator epsilon, and
   initialization;
8. parameter knowledge and dependence on unknown problem/trajectory values;
9. theorem conclusion, rate, probability, and stationarity notion;
10. theorem/assumption number and version;
11. coverage of source-interface `rho=2`: `YES`, `NO`, or `CONDITIONAL`;
12. assumption inclusion: stronger, weaker, incomparable, or equivalent;
13. formula-level reason, including both non-implications for incomparability;
14. collision status: direct, equivalent, adjacent, or none.

## 6. Inclusion and equivalence criteria

- **Direct collision:** one primary theorem, under the same source Adam update
  (allowing notation-only reindexing), same stochastic oracle/noise class or a
  strict generalization of it, and an assumption class containing the frozen
  global `rho=2` class, yields the same or stronger high-probability
  stationarity conclusion without unavailable parameter knowledge.
- **Equivalent collision:** a theorem plus explicit parameter/definition map
  is mutually inclusive with the frozen class and algorithm; differences are
  notation, norm equivalence with fully accounted dimension constants, or
  deterministic/bias-correction reindexing that leaves trajectories and
  quantifiers identical.
- **Adjacent:** at least one material field differs—optimizer, global versus
  local smoothness, coordinatewise versus operator norm, oracle/noise,
  parameter knowledge, or conclusion—and neither theorem formally subsumes
  the other under native inputs.
- **None:** no theorem-level mechanism or conclusion materially bears on the
  frozen boundary.
- **Incomparable assumptions:** must be supported by formulas and separate
  `A does not imply B` / `B does not imply A` witnesses or structural reasons.
  Terminology alone never establishes incomparability.

## 7. Terminal rules

Exactly one terminal is legal:

1. `C0-KILL — DIRECT OR EQUIVALENT THEOREM COLLISION`;
2. `C0-KILL — RHO=2 BOUNDARY NOT WELL-POSED UNDER FROZEN INTERFACE`;
3. `C0-CLOSE — DISTINCT BUT FAILS ICLR PAPER FLOOR`;
4. `C0-INCONCLUSIVE — EVIDENCE INSUFFICIENT, PARK WITHOUT CREDIT`;
5. `C0-PASS — DISTINCT CRITICAL BOUNDARY ELIGIBLE FOR SEPARATELY AUTHORIZED PROBE DESIGN`.

`C0-PASS` requires all six PI conditions simultaneously: no direct/equivalent
collision; well-posed source setting/quantifiers at `rho=2`; an explicit
non-surface proof obstruction; a plausible Adam-specific distinction from
GD/SGD; a shared positive/negative bridge; and no one-sentence paper-floor
defect. Failure of evidence is terminal 4, not a favorable inference.

## 8. Stop rules

Stop at the earliest of:

1. an authority/frozen-card hash mismatch;
2. a verified direct/equivalent collision;
3. a proof that the frozen boundary is empty or its source hyperparameter
   quantifiers are undefined without prohibited trajectory knowledge;
4. completion of all eight mandatory sources, the source proof-dependency map,
   backward/forward citation checks, and all material-neighbor comparisons;
5. exhaustion of any budget needed for a terminal judgment.

If terminal 1--3 becomes decisive, remaining searches may be used only to
verify that exact judgment, not to seek a rescue. Search non-hit, inaccessible
text, or ambiguity never implies passage.

## 9. Authorized output files

Create only the following C0 scientific/audit files and the authorized global
updates:

- `strategy/tb1/s01_collision/C0_AUDIT_PROTOCOL.md`;
- `strategy/tb1/s01_collision/SOURCE_THEOREM_RECONSTRUCTION.md`;
- `strategy/tb1/s01_collision/RHO2_PROOF_DEPENDENCY_MAP.md`;
- `literature/tb1/s01_collision/SEARCH_LOG.md`;
- `literature/tb1/s01_collision/SOURCE_LEDGER.md`;
- `literature/tb1/s01_collision/THEOREM_LINEAGE_MATRIX.md`;
- `literature/tb1/s01_collision/ASSUMPTION_INCLUSION_AUDIT.md`;
- `review/TB1_S01_C0_RED_TEAM.md`;
- `strategy/tb1/s01_collision/FINAL_DECISION.md`;
- if needed, `literature/references.bib`, `DECISION_LOG.md`, and finally
  `PROJECT_STATE.md`.

No plan, probe design, proof, counterexample, code, validation, solver,
experiment, Idea, Program, abstract, paper, or replacement Object file is
authorized.

## 10. Amendment rule

The protocol, queries, budgets, comparison fields, collision standards, stop
rules, and terminals cannot be loosened after observation. A source URL or
bibliographic typo may be corrected only by an append-only amendment that
states time, reason, old/new value, and whether any C0 result had been observed.
No correction can add budget, query terms, a source slot, or change a terminal.
