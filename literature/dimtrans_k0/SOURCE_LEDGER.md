# DIMTRANS-K0 theorem-level source ledger

| ID | Primary source/result | Quantifiers and access | Comparison to DIMTRANS-K0 |
|---|---|---|---|
| DT-S01 | Hanneke et al., *Data Selection for ERMs* (COLT 2025), Theorem 1, Proposition 2, Section 5 | finite population; original points; repeated unweighted selection; Theorem 1 exact in `d=1` | Same native ML object and benchmark.  Section 5 gives high-dimensional bounds, not the explicit `d=n>=4` family. |
| DT-S02 | Hanneke et al., *Open Problem: Data Selection for Regression Tasks* (COLT 2025), Question 1 | asks for `F(d,n)` for `d,n>1`; same normalization and repetition | Establishes the exact unresolved cell family; states no diagonal lower sequence. |
| DT-S03 | Tinarrage, *Sharp Approximate Caratheodory...* (2026), Theorem 3 | every simplex in the unit ball, all `d`, `k>=2`; repeated equal-weight vertices; sharp radius `R_{d,k}` | Closest exact lattice theorem, but enclosing-ball normalization replaces target variance `M(p)`.  It does not imply the unbalanced two-level lower family. |
| DT-S04 | Bomze--Gollowitzer--Yildirim (2014), Theorem 9 | exact Euclidean distance from standard simplex to denominator grid | Same grid and repetition; coordinate Euclidean norm, no arbitrary Gram or mass covariance. |
| DT-S05 | Mirrokni et al. (ICML 2017), Theorem 3.4 | equal-weight multiset, repetitions, ambient `l_p` radius, accuracy-dependent cardinality | Asymptotic approximate-Caratheodory bound, not fixed-`n` variance-normalized minimax. |
| DT-S06 | Reis--Rothvoss (2022), Theorems 2 and 4 | equal-weight convex-body approximation via discrepancy | Ambient-body normalization and order bounds; no `M(p)` or exact diagonal threshold. |
| DT-S07 | Chauvet--Ruiz-Gazen (2017), Theorem 1 | pivotal fixed-size unbiased sampling and Horvitz--Thompson variance comparison | Unbiased prescribed marginals and `1/n` reference; DIMTRANS uses a biased target-dependent count law and `1/(2n-1)` threshold. |
| DT-S08 | Babu--Kumar--Vatedka (AISTATS 2025), Lemma 5.1 and Theorems 5.2/5.4 | unbiased probability-type quantization, floor/ceiling mixtures | Same type lattice, different unbiased communication objective; no arbitrary-Gram Loewner statement. |
| DT-S09 | Chevallier (2018), Theorems III.2--III.3 | uniform empirical-measure quantization with constructible atom locations | Equal weights but not restricted to original support; Wasserstein rather than variance normalization. |
| DT-S10 | Grimmett (2004), stochastic apportionment construction | quota and expectation fairness for integer allocations | Controls marginals/quotas, not the target-centred covariance matrix for all feature Grams. |
| DT-S11 | Hayakawa (2026), Theorem 4 and RKHS transfer | positive nonuniform convex weights on an i.i.d. fixed pool; `O(d/N)` convex-hull error | Current quadrature neighbor, but optimized positive weights and random-pool access differ from fixed-denominator equal weights. |

## Controlling verdict

`NO DIRECT COLLISION LOCATED; NOT NOVELTY-CLEARED; NOVELTY CREDIT = 0`.
