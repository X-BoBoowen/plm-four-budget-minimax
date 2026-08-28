# PLM-MIXED-LB-P1 Search Log

Audit date: `2026-08-14` (Asia/Shanghai).

## Rule of evidence

This is a theorem-lineage collision search, not a keyword novelty search. A
search result counts only after the underlying theorem's model, target, loss,
learner access, quantifiers and radius interface have been compared with the
frozen P1 theorem. A query non-hit is recorded only as search coverage and
never as evidence of novelty.

## Sources and version checks

The audit used primary arXiv records, OpenReview search, official
ICLR/NeurIPS/ICML/COLT/AISTATS/ALT/JMLR or PMLR proceedings/search pages where
available, and theorem/reference trails in the retained full texts. The five
controlling full texts were already retained under
`literature/plm_4b_form_a0/sources/`; no new PDF was needed.

| Date | Record or search surface | Action and scope | Outcome used in the audit |
|---|---|---|---|
| 2026-08-14 | arXiv:2606.06368 | Verified current version (`v1`), Appendix A.1 model, Eq. (3.1), Theorem A.1 and references | Exact frozen experiment and matching upper; published lower leaves the mixed face open |
| 2026-08-14 | arXiv:2607.21541 | Verified `v1`; inspected Cor. 2.2, Prop. 2.3 and Cor. 3.2 | Shared-radius lower is not the frozen asymmetric face; TAME supplies the closest matching upper |
| 2026-08-14 | arXiv:2512.17341 | Verified current `v2`; inspected Theorems 6.1 and 7.5 and their assumptions/proofs | Anchored-neighborhood product lower and ECC-numerator PLM result; no public-class `H_n` theorem |
| 2026-08-14 | arXiv:2507.02275 and official NeurIPS 2025 record | Verified `v3`, Theorem 3.1, proof lineage and proceedings metadata | Closest PLM-coefficient fuzzy construction; anchored fitted nuisances and quantile loss remain different |
| 2026-08-14 | arXiv:2305.04116 | Verified current `v2`; inspected fuzzy-hypothesis/ECC lower lineage | General mechanism ancestor with anchored pilots, different functional and squared loss |
| 2026-08-14 | PMLR 291 (COLT 2025) | Verified Gu's open-problem note and cited bracket | Historical motivation only; not the controlling four-budget theorem |

## Synonym families searched

Queries were run individually and in combinations with `partially linear`,
`semiparametric`, `lower bound`, `minimax`, `fuzzy hypotheses`, and the author
names of the controlling papers:

1. `mixed approximation stochastic error`;
2. `critical-radius nuisance class` and `localized Rademacher nuisance`;
3. `black-box semiparametric minimax lower bound`;
4. `public nuisance hypothesis class` and `learner knows nuisance class`;
5. `partially linear model fuzzy hypotheses`;
6. `orthogonal dictionary mixture lower bound`, `Walsh mixture lower bound`,
   and `random sign semiparametric lower bound`;
7. `product nuisance lower bound` and `approximation error estimation
   complexity product`;
8. `asymmetric nuisance-error face` and `mixed nuisance error minimax`;
9. `growing finite class minimax lower bound`;
10. `structure-agnostic PLM coefficient`, `ECC lower bound`, `anchored
    neighborhood`, and `binary treatment lower bound`.

Searches also followed the backward fuzzy-hypothesis/ECC lineage in the five
full texts and checked 2025--2026 author/current-result records around the
controlling papers. Broad venue searches did not produce a theorem with all
frozen fields. This non-hit is not used in the verdict; the verdict rests on
the explicit reductions in `REDUCTION_AUDIT.md`.

## Search stopping rule

The search stopped after the controlling source, the current forward source,
the two closest anchored-neighborhood coefficient/functional results, and the
foundational structure-agnostic fuzzy lineage had all been reduced field by
field. Further search-result pages repeated these theorem families without a
new input interface. The audit is dated rather than claimed exhaustive.

