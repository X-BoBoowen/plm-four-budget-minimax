# PMOE-C0 Frozen Source-Reconstruction Schema

**Status:** `FROZEN — PRE-PRIMARY-REREAD`  
**Freeze time:** `2026-08-11T18:01:43.7004387+08:00`

The controlling source is Chowdhury et al., *Patch-level Routing in Mixture-of-Experts is Provably Sample-efficient for Convolutional Neural Networks*, ICML 2023. Reconstruction must come from the primary full text, not the R4 summary.

## Required source fields

1. Bibliographic metadata and primary URL.
2. Exact data distribution and every pattern-set/separation predicate.
3. pMoE equation (1), with dimensions and aggregation.
4. Router score, softmax gate, top-`l` selection, and tie behavior.
5. Expert architecture, ReLU, width, initialization, and fixed output weights.
6. Loss, mini-batch sampling, router/expert joint-SGD updates, step sizes, sample reuse, and `T=N/B` convention.
7. Assumption 4.4 verbatim mathematical content, with equation/line locator.
8. Quantifier matrix for experts, labels, pattern sets, inputs, iterations, and probability space.
9. Whether Assumption 4.4 asserts inclusion, maximal gate value, margin, persistence, or a fixed expert identity.
10. Theorem 4.5 verbatim premises and conclusion, including all asymptotic dependencies and probability.
11. Every additional premise used after Assumption 4.4: initialization, expert growth, margins, concentration, generalization, independence, routing persistence, and sample schedule.
12. Exact proof locations where Assumption 4.4 enters.
13. Author statement about proving Assumption 4.4 or joint-routing dynamics.
14. Whether the assumption is a sufficient proof device, a claimed native behavior, or both.
15. Exact source gap that remains after deleting what the paper already proves.

## Exactness rules

- Preserve the paper's symbols even when they conflict with R4 notation; provide an explicit translation table.
- Do not infer “all population inputs,” “all future times,” a margin, or high probability unless the source text quantifies it.
- Distinguish deterministic assumptions from probability events.
- Distinguish training-set statements from distribution-support statements.
- Mark absent tie behavior or probability explicitly as `NOT SPECIFIED IN SOURCE`.
- If R4-C02 strengthens or changes the assumption, record `R4-C02 FORMULATION MISMATCH — HISTORICAL CARD REMAINS CLOSED`.

