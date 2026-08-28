# Certificate and Post-Signal Audit

## Counterexample certificate

| Requirement | Result |
|---|---|
| Unique frozen claim/version | Pass: PMLR 267 Appendix A.2 oracle-removal statement. |
| Explicit finite object | Pass: one point, two hypotheses, rational uniform prior, point-mass `rho`. |
| Every premise of frozen proof step | Pass. |
| Strict conclusion failure | Pass: dependence residual `1/8`; oracle/decoupled correlation gap `1`. |
| Exact arithmetic | Pass; denominators at most four. |
| Independent verification | Pass: joint table and variance identity. |
| Scope control | Pass: labeled `PROOF-STEP COUNTEREXAMPLE ONLY`. |

This is a complete certificate against the frozen independence/preservation assertion. It is not a theorem-level counterexample because it neither shows that no legal feature distribution works nor falsifies the universal conclusion of Theorem 4.1.

## Repair certificate

Fail. The first gap is localized, but no repair satisfies all of: printed ADC notion, target-independent sampler, unrestricted prior/distribution, complete proof, and downstream implication to Theorem 4.1. The coherence condition in R2 is only a conditional lemma; R1 changes access; R3 weakens target mass.

## Verification certificate

Fail. The frozen claim is contradicted by exact finite dependence and correlation calculations. The broader printed theorem was not independently proved or disproved.

## Post-signal theorem-lineage/collision check

The exact proof-step witness triggered the bounded post-signal check.

- **All KM versions:** only arXiv v1 and PMLR final were public; both contain the step. No erratum or author repair was located.
- **FKS 2026:** publicly announces an unspecified flaw, so this kernel cannot claim priority for the existence of a problem. FKS does not publish this finite witness or a repaired theorem.
- **KMS 2020:** already emphasizes the shared `exists P forall D,h` quantifier; it does not contain this oracle-decoupling witness.
- **Feldman SQ characterization:** randomized SQ covers/statistical dimension do not imply an embedding sampler and do not repair the step.
- **Probabilistic rank/sign rank/margin complexity/discrepancy:** Sherstov supplies the upstream product-correlation relation; the failure occurs when target-dependent correlation is converted into a target-independent feature sampler.
- **Boosting:** Freund--Schapire and later boosting work use sequential reweighting. They do not resolve the ex ante shared-`E` requirement.
- **Forward window 2025-08-10 to cutoff:** no public theorem-level correction or equivalent exact witness was located. This non-hit gives no novelty credit.

Collision disposition: no direct public repair/counterexample text was found, but FKS's explicit public flaw notice prevents any originality claim. The result has diagnostic value only unless a theorem-level counterexample or admissible repaired theorem is later certified.

## Overall certificate class

`PARTIAL STRUCTURAL RESULT — NO CLAIM-LEVEL THEOREM CERTIFICATE`.

