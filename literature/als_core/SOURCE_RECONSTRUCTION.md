# ALS-CORE-K0 source reconstruction

**Reconstruction date:** 2026-08-10 (Asia/Shanghai)  
**Status:** source-level reconstruction completed before any ALS-CORE protocol, target, derivation, or experiment.  
**Freshness verdict:** no direct same-algorithm/same-model resolution was located in the bounded search. This is permission to continue the kernel, not novelty evidence.

## 1. Source question

Arvanitakis, Srinivas, and Vijayaraghavan (COLT 2026) ask for the smallest algorithmic rank `k=k(r)` for which ALS or related iterative methods decompose a rank-`r` third-order tensor from random initialization. Their source-native primary model is a smoothed instance: arbitrary well-conditioned `n x r` factor matrices receive independent Gaussian perturbations with covariance `(rho^2/n) I`, with `rho = 1/poly(r)`. They expressly identify independent Gaussian/random-unit factor tensors as an interesting random-instance subcase.

The public open problem has two valid directions:

- an upper bound with `k=o(r^2)` and polynomial dependence on `n,r,log(1/epsilon)`;
- a random/smoothed-instance obstruction requiring `k >= r^(1+c)` for a universal `c>0`.

It does **not** state or imply an `r log r` threshold.

## 2. Exact 2025 theorem/algorithm distinction

The NeurIPS 2025 paper's Algorithm 1 is a **parallel/Jacobi** ALS variant. From old factors `(X^t,Y^t,Z^t)`, it computes all three minimum-norm least-squares solutions independently:

```text
X^(t+1) = T_(1) (Z^t odot Y^t) [(Z^t odot Y^t)^T(Z^t odot Y^t)]^dagger
Y^(t+1) = T_(2) (Z^t odot X^t) [(Z^t odot X^t)^T(Z^t odot X^t)]^dagger
Z^(t+1) = T_(3) (Y^t odot X^t) [(Y^t odot X^t)^T(Y^t odot X^t)]^dagger.
```

Equivalently, the paper writes each update using the transpose of the Moore--Penrose pseudoinverse of the Khatri--Rao design. There is no resampling, truncation, regularization, orthogonalization, deflation, line search, or stated rebalancing in Algorithm 1. Initialization is i.i.d. `N(0,1)` in all three `n x k` factor matrices. A singular subproblem is resolved by the Moore--Penrose minimum-norm solution. The algorithm checks the objective after each candidate mode update and returns once the squared Frobenius error is at most `epsilon`.

Theorem 2.1 assumes `k` between a constant multiple of `r^2` and `n^gamma`, polynomially conditioned factor matrices, and probability `1-o(1)` over the Gaussian initialization. It guarantees a rank-`k` reconstruction of small Frobenius objective in `O(1)` iterations; it does not promise recovery or matching of individual components. The proof makes the updated pairwise Khatri--Rao design span an `r^2`-dimensional true pair-feature space.

The supplement explicitly labels Algorithm 1 non-standard and contrasts it with standard **sequential/Gauss--Seidel** ALS:

```text
X^(t+1) uses (Y^t,Z^t);
Y^(t+1) uses (X^(t+1),Z^t);
Z^(t+1) uses (X^(t+1),Y^(t+1)).
```

Only the parallel variant has the theorem. The supplement reports experiments, not a theorem, for the standard sequential implementation.

## 3. Exact public sequential implementation used by the source

The authors' supplementary `als-par.py` calls TensorLy 0.9.0 `parafac(tensor, rank=k, n_iter_max=100, init='random')`. Requirements pin `tensorly==0.9.0`. Inspection of the official 0.9.0 wheel gives the following defaults and code path:

- sequential mode order `0,1,2`;
- `init='random'` draws every factor entry i.i.d. `Uniform[0,1)` (not Gaussian);
- weights are all one and `normalize_factors=False`;
- for mode `m`, form the Hadamard product of all other factor Grams;
- solve the transposed Gram system with `tl.solve`; there is no Moore--Penrose fallback in this implementation;
- `l2_reg=0`, `orthogonalise=False`, `linesearch=False`, no mask, no sparsity, no resampling;
- stop by the default absolute change in relative reconstruction error `< 10^-8` or after the supplied iteration cap;
- an exactly singular Gram raises a backend linear-solve failure rather than selecting a minimizer.

The source experiment generated independent Gaussian ground-truth factor matrices, used fully random initialization, ran 20 trials per `(n,r,k)`, and used 100 iterations for `n=500` or 20 iterations for `n=1000`. It found a smoother subquadratic empirical transition for sequential ALS but did not resolve its scaling.

This source/code discrepancy matters: the parallel theorem's Gaussian initialization and pseudoinverse rule cannot be silently assigned to the sequential TensorLy experiment.

## 4. Closest results and exact non-collisions

| Work | Algorithm/model/result | Why it is not a direct resolution |
|---|---|---|
| Arvanitakis--Srinivas--Vijayaraghavan 2025 | parallel/Jacobi minimum-norm ALS, general polynomially conditioned exact rank-`r` tensor, `k=O(r^2)` | different update schedule; quadratic, not subquadratic |
| Wang--Wu--Lee--Ma--Ge 2020 | specially designed gradient method/mean-field analysis for symmetric overparameterized tensor factorization | not ALS; different parameterization and much larger rank bound |
| Sharan--Valiant 2017 | Orthogonalized ALS with explicit orthogonalization and deflation-style component handling | algorithm modification forbidden by K0 |
| Ge--Ma 2017 | fourth-order random overcomplete landscape and gradient ascent | different order, objective, and algorithm |
| Anandkumar et al. 2014 and related work | robust tensor power iteration/deflation for orthogonally decomposable tensors | not coupled vanilla CP-ALS |
| Uschmajew 2012 | local convergence of CP-ALS under a positive-definite Hessian modulo scaling | assumes entry into a local basin; no random-init global phase transition |
| Tang--Chhor--Klopp--Zhang 2025 | ALS statistical/convergence theory after a Tucker/simultaneous-diagonalization initialization | initialization is nonrandom and algorithmic access differs |
| Rudelson 2011 and later Khatri--Rao embedding work | least-singular-value/subspace-embedding properties for random product matrices | supplies possible matrix tools, not coupled ALS dynamics or convergence |

## 5. Direct-resolution verdict

The bounded theorem-level search through the COLT/PMLR page, NeurIPS paper and supplement, the authors' public slide/page surface, exact-title/author/arXiv queries, 2025--2026 tensor/ALS queries, and the closest theorem families found no public result satisfying all of:

1. standard sequential vanilla CP-ALS;
2. independent random or the source smoothed third-order CP tensor;
3. random initialization with the same access model;
4. `k=o(r^2)` global convergence, an `Theta(r log r)` transition, or a random-instance superlinear lower bound.

Therefore the fatal direct-collision gate is not triggered. Search non-hit is not a theorem and confers no novelty credit.

## 6. Source artifacts and integrity

| Artifact | SHA-256 |
|---|---|
| COLT 2026 open-problem PDF | `0DB537F1500B91AD8F7F8B45DCB6C433ECA4693A2A217E652D4420688083B669` |
| NeurIPS 2025 paper PDF | `BC78A9E4C6255CA48A9CBDD573B6B6DE4E8A735641EDD1B6745559267FCFD1AF` |
| NeurIPS supplement archive | `CF1FA0DEA2E464FF17F29AD68DC500C66ADC83CC43B4E8991E06D34642DAC31C` |
| Author slides | `9A0CAB8F5362A458113563601D357A025F6B5A049E9D2A0A9CFD3AA88456DA84` |
| TensorLy 0.9.0 official wheel | `A393022FF1616A36C021496F46A955D94234D6BC8C42793F477A6BE8849F4873` |
| Wang et al. PDF | `FAD1F10B360AF530A512FD43EA0DC96F5D92EE1902E5ED00319B51CD0D7B0C35` |
| Sharan--Valiant PDF | `4CA44DB64AB9202245BFED02173594414188E95E8DC6DF6916EC7DA524001FE7` |
| Ge--Ma PDF | `7F67633306DC2DDF303E32E61E3935A8EA118CA2EC9BD261A8913F05EAB8307C` |
| Tang et al. PDF | `7DD151281A9801B6F0DCACBCB4EFEE4A303075D8EF83F351579FBA5039C6B971` |

All PDFs were extracted page-by-page. Relevant algorithm, theorem, open-problem, and experimental pages were checked against rendered page images; the machine text is not treated as authority when formula extraction is garbled.
