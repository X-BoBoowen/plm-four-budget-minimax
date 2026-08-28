# PLANARSEL-K2 targeted primary-source ledger

Cutoff: `2026-08-12`.  Scope is restricted to the K2 bridge objects.  Four new
primary full texts were inspected, below the frozen cap of ten.  All K0/K1
sources remain inherited and are not re-credited.  Search non-hit gives no
novelty credit.

## New primary full texts

| ID | Primary source | Bias | Fixed count sum | Matrix guarantee | K2 comparison |
|---|---|---|---|---|---|
| K2-PS-01 | Arnaud Tripet and Yves Tillé, **Balanced Sampling With Inequalities: Application to Category Bounding, Matrix Rounding, and Spread Sampling**, JASA 121(553):796-806, 2026, DOI `10.1080/01621459.2025.2550667`; [full article](https://www.tandfonline.com/doi/abs/10.1080/01621459.2025.2550667). | Explicitly unbiased inclusion probabilities. | Yes; equality constraint fixes sample size, inequalities bound category totals. | Balancing/rounding constraints and a variance-estimator formula, not a universal target-centered Loewner factor. | Closest new operational collision.  It can force floor/ceiling category counts, but its unbiasedness cannot satisfy K2's sharp rare-mass CD threshold, and it does not state `S<=M(p)/(2n-1)`. |
| K2-PS-02 | Nithish Suresh Babu, Ritesh Kumar, Shashank Vatedka, **Unbiased Quantization of the L1 Ball for Communication-Efficient Distributed Mean Estimation**, AISTATS/PMLR 258:1270-1278, 2025; [primary PDF](https://raw.githubusercontent.com/mlresearch/v258/main/assets/babu25a/babu25a.pdf). Local 22-page copy SHA-256 `5CF0380CE018FCEBA82334C0117E4D4D3776905EB73B252E637166C40FEB7D2B`. | The main type sampler is unbiased; Section 5.1 also studies deterministic biased nearest-type quantization. | Yes for probability types with denominator `m`. | Scalar Euclidean MSE, dimension/rate normalization. | Theorem 5.2 represents every `p` as a convex combination of floor/ceiling types and Lemma 5.1 samples it in `O(d)`, but Theorem 5.4 is a scalar worst-case MSE bound, not an `M(p)`-relative Loewner theorem.  The biased variant is deterministic, so it supplies no four-count moment law. |
| K2-PS-03 | Benjamin Doerr, Tobias Friedrich, Christian Klein, Ralf Osbild, **Unbiased Matrix Rounding**, SWAT 2006; [arXiv primary full text](https://arxiv.org/abs/cs/0604068). Local 13-page copy SHA-256 `BB6010D7753D6DDA08183018C70FA5C569A599B03D07A7DDB915532893676B0E`. | Entrywise unbiased randomized rounding. | Preserves rounded row/column/whole-table totals within prescribed integer errors. | Interval discrepancy below constants; no covariance/Loewner statement. | Its Theorem 3 is a stronger combinatorial balance guarantee in a different table object, but mandatory marginal unbiasedness and absence of `M(p)` normalization prevent a direct K2 implication. |
| K2-PS-04 | Yuriy A. Reznik, **An Algorithm for Quantization of Discrete Probability Distributions**, DCC 2011; [author full text](https://reznik.org/papers/DCC11_quantization_of_distributions.pdf). Local 10-page copy SHA-256 `975A073CF5D38002E327BE3E5EC6F01B1FA85DA9833F51A1AB5FD8C07F793170`. | Deterministic nearest-type quantization; Section III-E shifts to biased reconstruction lattices. | Output is a denominator-`n` type or shifted type. | Covering radii for `L1`, `L2`, `L-infinity` and KL, primarily high-rate/asymptotic. | The shifted biased types are reconstruction points rather than probability laws over legal empirical counts; no centered second moment, full Loewner guarantee, sharp `1/(2n-1)` factor or exact all-`n` core atlas is given. |

## Reused closest K1 families

- Gandhi et al. dependent rounding and Chekuri--Vondrák--Zenklusen swap
  rounding preserve marginals and provide negative correlation, not the sharp
  target-centered matrix guarantee.
- Deville--Tillé cube sampling and Tripet--Tillé inequalities impose auxiliary
  balance; neither states the K2 normalization.
- Grimmett and Golz--Peters--Procaccia give unbiased quota/apportionment laws;
  K2's rare threshold proves why unbiasedness alone cannot cover the target.
- The K1 hypergeometric theorem supplies equality only on `Gamma_{2n}` and is
  not re-credited.

## Source-level conclusion

The newest and closest works strengthen unbiased type rounding, controlled
matrix rounding and inequality-balanced sampling.  K2's structural mechanism
is different: it deliberately uses target-dependent bias to match a full
centered-moment matrix relative to `M(p)`.  No inspected source directly proves
the rare-face lemma, the single-cell n4 atlas, or the all-real-mass core
certificate.  This is a no-direct-collision result, not a novelty claim.

