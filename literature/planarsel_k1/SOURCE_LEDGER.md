# PLANARSEL-K1 primary-source ledger

Cutoff: `2026-08-12T23:59:59+08:00`.  The K0 ledger's thirteen primary full
texts remain inherited evidence, including both governing Hanneke et al.
papers, Tinarrage 2026, and Chauvet--Ruiz-Gazen 2017.  K1 inspected eight
additional primary full texts, below the frozen cap of fifteen.  Search
non-hits receive no novelty credit.

## New primary full texts

| ID | Primary source and full-text evidence | Theorem-level content | PLANARSEL comparison |
|---|---|---|---|
| K1-PS-01 | Rajiv Gandhi, Samir Khuller, Srinivasan Parthasarathy, Aravind Srinivasan, **Dependent Rounding and its Applications to Approximation Algorithms**, JACM 53(3):324--360, 2006; [author PDF](https://www.cs.umd.edu/~samir/grant/jacm06.pdf). Local 33-page copy SHA-256 `30EB4CA922CDB699E86453BAE530AB13C5E599A128F2704723A696F1DFFA0AFD`. | Preserves marginals and degree/cardinality constraints and supplies negative correlation for relevant variable groups. | Unbiased binary rounding of a hypersimplex; no target-centered biased count distribution, Loewner MSE constant, or `1/(2n-1)` theorem. |
| K1-PS-02 | Chandra Chekuri, Jan Vondrak, Rico Zenklusen, **Dependent Randomized Rounding via Exchange Properties of Combinatorial Structures**, FOCS 2010:575--584; [author PDF](https://theory.stanford.edu/~jvondrak/data/matroid-rounding.pdf). Local 10-page copy SHA-256 `02263ACC5E08C303459CC290D488542D3B9771E2E92A6D1DB0C1978D87BFE103`. | Swap rounding preserves the mean on matroid(-intersection) polytopes and proves negative correlation / Chernoff-type concentration. | Different binary ground-set object and tail guarantee.  Negative correlation does not imply the required full `2x2` target covariance bound, and unbiasedness is provably impossible in K1's rare-mass regime. |
| K1-PS-03 | A. A. Ageev, M. I. Sviridenko, **Pipage Rounding: A New Method of Constructing Algorithms with Proven Performance Guarantee**, JCO 8:307--328, 2004; [author PDF](https://www.cs.toronto.edu/tss/files/papers/Ageev-Sviridenko2004_Article_PipageRoundingANewMethodOfCons.pdf). Local 22-page copy SHA-256 `290DC87893497FD1537233DE5578A84A888D1435B27CEEE86C2D4510664AC419`. | Deterministic path/cycle rounding preserves assignment/budget feasibility and monotone objective surrogates. | No probability law, covariance matrix, variance normalization, or all-`n` simplex-grid constant. |
| K1-PS-04 | Geoffrey Grimmett, **Stochastic Apportionment**, American Mathematical Monthly 111(4):299--307, 2004; [author PDF](https://www.statslab.cam.ac.uk/~grg1000/papers/usapport.pdf). Local 10-page copy SHA-256 `5361D9FABF66F15FC55B4AA01A8AFBFFAF42AA0D86E58B14DBEB6CC12D5200B6`. | Constructs randomized quota-respecting allocations with expected seats equal to quotas (without lower bounds). | Same integer count simplex and unbiasedness, but the conclusion is quota/fairness, not a sharp quadratic matrix guarantee. |
| K1-PS-05 | Paul Golz, Dominik Peters, Ariel D. Procaccia, **In This Apportionment Lottery, the House Always Wins**, [arXiv:2202.11061](https://arxiv.org/abs/2202.11061). Local 33-page copy SHA-256 `3FC44D995DA7AB4FE6DE3A7F16DC5E65CD13E19161617875D7BB9227D6124F5E`. | Cumulative dependent rounding yields quota, ex-ante proportionality, and house monotonicity; perfect-matching representation is explicit. | Preserves marginals across house sizes but does not optimize or bound PLANARSEL's centered second moment in Loewner order. |
| K1-PS-06 | Jean-Claude Deville, Yves Tille, **Efficient Balanced Sampling: The Cube Method**, Biometrika 91(4):893--912, 2004; [primary full text](https://doc.rero.ch/record/296198/files/914893.pdf). | Constructs approximately balanced fixed-size samples with prescribed inclusion probabilities using flight/landing phases. | Auxiliary-total balance is input-dependent and may be approximate; no universal variance factor relative to categorical `M(p)`, and the selected units form a without-replacement population rather than category counts with repetition. |
| K1-PS-07 | Vincent Loonis, Xavier Mary, **Determinantal Sampling Designs**, [arXiv:1510.06618](https://arxiv.org/abs/1510.06618). | Gives fixed-size designs with prescribed first-order inclusion probabilities, exact variance formulas, and Schur--Horn constructions. | The design is over a supplied finite ground set; optimal kernels depend on that ground set/target variable.  It neither states the three-category biased CD condition nor the sharp all-mass constant. |
| K1-PS-08 | Jose Correa, Paul Golz, Ulrike Schmidt-Kraepelin, Jamie Tucker-Foltz, Victor Verdugo, **Monotone Randomized Apportionment**, [arXiv:2405.03687](https://arxiv.org/abs/2405.03687). | Studies randomized quota methods with ex-ante proportionality and higher-order correlation monotonicity; connects Sampford sampling and dependent rounding. | Correlation monotonicity and quota do not imply the target matrix MSE.  Its mandatory unbiasedness is incompatible with K1's sharp rare-mass regime. |

## Reused closest sources

- Hanneke--Moran--Shlimovich--Yehudayoff 2025 defines the native repeated
  support-selection problem and leaves fixed planar values open beyond the
  reported `n=2` cell.
- Tinarrage 2026 proves a sharp simplex-grid covering theorem under an
  enclosing-radius normalization, not target variance.
- Chauvet--Ruiz-Gazen 2017 proves pivotal sampling variance no larger than
  multinomial sampling for Horvitz--Thompson totals.  The bound is relative
  to the `1/n` multinomial factor; it does not supply the sharper
  `1/(2n-1)` factor.  Its own numerical variance ratios can exceed the
  required relative factor `n/(2n-1)`.

## Field-level conclusion

The literature contains all standard ingredients surrounding the K1 partial:
finite-population correction, hypergeometric covariance, unbiased quota
rounding, negative correlation, balanced sampling, and SDP/minimax duality.
Accordingly, none of those ingredients receives novelty credit.  No inspected
primary theorem directly proves or refutes, for every real three-category
mass and all `n`, the target-dependent biased Loewner certificate (CD).  This
is a no-direct-collision finding, not a novelty claim.
