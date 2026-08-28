# ONEBIT-K0 certificate audit

## Evidence hierarchy

1. Official COLT/PMLR open-problem statement and model.
2. Public arXiv v1 PDF of the claimed direct resolution.
3. Exact model/quantifier comparison.
4. Full proof-interface inspection: query compilation, conditional decoupling, rate calculation, and Borel representation.
5. Exact-title/version/follow-up search through the execution cutoff.

Search non-hit is used only to report the absence of a later public correction, never as proof of correctness or novelty.

## Direct-resolution checklist

| Requirement | Evidence | Verdict |
|---|---|---|
| Same source class | Miao Sec. 1.1 and Thm. 2.1 | PASS |
| Arbitrary measurable non-adaptive queries | Def. 1.1; fixed Borel sets in App. D | PASS |
| All query sets fixed before bits | protocol summary Sec. 3.5; proof of Thm. 2.1 | PASS |
| Legal randomness | independent public seed; public-coin subclass of allowed model | PASS |
| Decoder unrestricted enough | full transcript and seed; decoder-only center dependence | PASS |
| Uniform risk | supremum over complete `D(k,lambda,sigma)` | PASS |
| Normalized confidence | theorem covers every `delta<1/2`, hence `1/3` | PASS |
| Target `k=2` order | Thm. 2.1 with `sigma=1`, fixed `delta` | PASS |
| No interval/threshold substitution | periodic/coloring Borel sets are nonlocal | PASS |
| Moment centered correctly | theorem and proof use central `k`-moment; post-localization inflation is proved | PASS |

## Proof-interface audit

The main potential quantifier trap is that the center `c` is decoded from localization bits. Lemma 2.3 conditions on that transcript while preserving independence of disjoint refinement samples and public seeds. The sets themselves are seed-measurable and center-independent; only the numerical decoder weights depend on `c`. Appendix D makes this distinction explicit for every query.

At `k=2`, the dyadic proof uses a pointwise sum over boundary-crossing scales before taking expectation. This avoids a second logarithm that separate per-scale Markov bounds would introduce. The terminal aliasing bias is controlled from the centered moment after localization. The continuous proof independently obtains the same rate by a compactly supported random-grid identity.

## Exact / heuristic computation audit

- Decisive certificate: exact theorem and symbolic set-inclusion argument.
- Local PDF extraction: mechanical reading aid only.
- Floating-point evidence: none used.
- Enumeration/LP/MILP: none run.
- Solver non-hit: none.
- Numerical experiments in the external paper: not needed for the terminal decision.

## Caveat

Miao v1 is a recent public preprint and has not yet passed peer review. This audit confirms model identity and a coherent proof architecture; it is not a journal-grade independent proof verification. The PI's terminal wording is `DIRECT RESOLUTION FOUND`, which is satisfied by a direct public theorem, not `COMMUNITY-VALIDATED RESOLUTION`.

## Certificate class

`DIRECT RESOLUTION FOUND`

No A/B/C/D kernel signal was generated because the source-stage terminal gate preceded kernel execution.
