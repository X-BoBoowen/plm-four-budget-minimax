# Closest-theorem comparison

## 1. Oseledets--Rakhuba--Uschmajew (2022)

- **Title:** *Local convergence of alternating low-rank optimization methods
  with overrelaxation*.
- **Authors / venue:** Ivan V. Oseledets, Maxim V. Rakhuba, André Uschmajew;
  *Numerical Linear Algebra with Applications* 30(3), 2023; arXiv v2, 2022.
- **Link:** https://arxiv.org/abs/2111.14758.
- **Closest results:** Theorem 2.3 and Theorem 3.1.
- **Setting:** matrix factorization and tensor-train quotient geometries;
  smooth alternating optimization/SOR with positive-semidefinite Hessian,
  positive block diagonal, and Hessian kernel exactly equal to group-orbit
  redundancy.
- **Conclusion:** local asymptotic linear convergence on a complementary
  quotient for `0<omega<2`.
- **Residual difference:** it does not analyze CP's block-Walsh overcomplete
  fiber, prove the K1 tangent/kernel equality, or report the K1 spectrum. Its
  theorem becomes relevant only after K1's decisive tangent and Hessian audits
  have independently been supplied.
- **Four-way K1 conjunction:** nonsingular Gram: abstractly yes under block
  assumptions; `k=Theta(r log r)`: no; constant positive loss: not the object;
  K1 normal stability: no.

## 2. Uschmajew (2012)

- **Title:** *Local Convergence of the Alternating Least Squares Algorithm for
  Canonical Tensor Approximation*.
- **Author / venue:** André Uschmajew; *SIAM Journal on Matrix Analysis and
  Applications* 33(2), 639--652.
- **DOI:** https://doi.org/10.1137/110843587.
- **Closest result:** the paper's main local-convergence theorem; the accessible
  publisher record does not expose the internal theorem number, so no number is
  invented here.
- **Setting:** canonical tensor approximation by nonlinear Gauss--Seidel/ALS.
- **Key hypothesis:** Hessian positive definite modulo CP scaling
  indeterminacy.
- **Residual difference:** K1 has a `2 ell b^3`-dimensional exact-
  refactorization manifold, far larger than the `2k` scaling gauge. The 2012
  hypothesis cannot be invoked until this extra kernel is identified and
  quotiented. The source does not give the Walsh construction or positive-loss
  classification.
- **Four-way K1 conjunction:** nonsingular Gram: compatible; width: no;
  constant positive loss: no; exact normal spectrum: no.

## 3. Yang (2023)

- **Title:** *On global convergence of alternating least squares for tensor
  approximation*.
- **Author / venue:** Yuning Yang; *Computational Optimization and Applications*
  84, 509--529.
- **DOI:** https://doi.org/10.1007/s10589-022-00428-1.
- **Closest result:** Theorem 3.3 (global convergence under the paper's
  positive-definiteness/selection conditions).
- **Setting/conclusion:** subsequential/global convergence of CP-ALS when
  partial Hessian positive eigenvalues remain controlled, including properly
  selected solutions in semidefinite cases.
- **Residual difference:** convergence to a critical point is not a normal-
  stability classification of this fixed manifold. It supplies neither the
  block-Walsh object nor its tangent and full Jacobian.

## 4. Hu--Iwen--Needell--Wang (2025)

- **Title:** *Convergence of the alternating least squares algorithm for CP
  tensor decompositions*.
- **Authors / status:** Nicholas Hu, Mark A. Iwen, Deanna Needell, Rongrong
  Wang; arXiv:2505.14037v1.
- **Link:** https://arxiv.org/abs/2505.14037.
- **Closest results:** Theorems 3.2 and 3.4.
- **Setting/conclusion:** quantitative local polynomial convergence for
  orthogonally decomposable tensors and linear convergence for incoherent
  exact decompositions, measured by factor angles; a standard sequential
  extension is discussed.
- **Residual difference:** the fitted rank corresponds to the target
  decomposition and the conclusion is recovery of its components. K1 uses
  `k>r`, remains at loss `1/sqrt(2)`, has repeated/overcomplete Walsh columns,
  and studies a nonisolated fixed manifold rather than convergence to the true
  orthogonal components.

## 5. Chen--Li--Lu (2020)

- **Title:** *Tensor Ring Decomposition: Optimization Landscape and One-loop
  Convergence of Alternating Least Squares*.
- **Authors / venue:** Ziang Chen, Yingzhou Li, Jianfeng Lu; *SIAM Journal on
  Matrix Analysis and Applications* 41(3), 1416--1442.
- **DOI:** https://doi.org/10.1137/19M1270689.
- **Closest result:** Theorem 3.3.
- **Setting/conclusion:** an explicit positive-objective spurious local minimum
  in an overparameterized tensor-ring representation; separate results give
  one-loop convergence at larger bond dimension.
- **Residual difference:** tensor ring is a cyclic tensor-network
  parametrization, not CP; its local-minimum construction, subproblems, bond
  dimension, and ALS map do not specialize to the frozen block-Walsh CP point.
  It is the closest positive-loss landscape analogue, not a direct collision.

## 6. Ge--Ma (2022)

- **Title:** *On the Optimization Landscape of Tensor Decompositions*.
- **Authors / venue:** Rong Ge, Tengyu Ma; *Mathematical Programming* 193,
  713--759; arXiv:1706.05598.
- **Link:** https://arxiv.org/abs/1706.05598.
- **Closest result:** main high-level local-maxima landscape theorem for a
  random overcomplete tensor objective.
- **Setting/conclusion:** random overcomplete components and a gradient-ascent
  polynomial objective; sufficiently high local maxima are approximately
  global.
- **Residual difference:** different objective, algorithm, stochastic model,
  and fixed-point notion; no CP least-squares ALS normal manifold.

## 7. Wang--Wu--Lee--Ma--Ge (2020)

- **Title:** *Beyond Lazy Training for Over-parameterized Tensor
  Decomposition*.
- **Venue:** NeurIPS 2020.
- **Link:** https://arxiv.org/abs/2010.11356.
- **Closest result:** Theorem 3 and its escape lemmas.
- **Setting/conclusion:** a regularized gradient method with reinitialization
  and scalar-mode switches can fit an overparameterized symmetric tensor.
- **Residual difference:** the method is intentionally not vanilla sequential
  ALS and the theorem studies global approximate fitting, not a nonsingular
  positive-loss ALS fixed manifold.

## 8. Hu--Ye (2026)

- **Title:** *Generic Linear Convergence for Algorithms of Nonlinear Least
  Squares over Smooth Varieties*.
- **Authors / venue:** Shenglong Hu, Ke Ye; *Mathematics of Operations Research*,
  articles in advance, 2026.
- **DOI:** https://doi.org/10.1287/moor.2025.1060.
- **Closest result:** the main generic linear-convergence theorem and its
  partially orthogonal tensor-approximation application.
- **Setting/conclusion:** troublesome image singularities are generically
  avoided under standard iterative assumptions; a classical alternating
  polar-decomposition/ALS method has generic linear convergence.
- **Residual difference:** it does not analyze CP's deliberately singular,
  overcomplete fixed fiber or the frozen sequential normal-equation map, and
  it gives no positive-loss Walsh obstruction.

## Collision verdict

None of the inspected results supplies the K1 construction and its decisive
conjunction. Gate B therefore records no direct theorem-level collision. This
does not imply novelty, priority, or publication value.

## Post-signal field-level comparison

After the normal spectrum was known, the comparison was rerun with the four
decisive fields held fixed:

| Primary lineage | Same map and access | Same positive-loss object | Same width | Same normal theorem |
|---|---|---|---|---|
| Uschmajew 2012 | sequential CP-ALS, locally adjacent | no; Hessian positive modulo standard indeterminacy | no | no extra Walsh-fiber tangent/spectrum |
| Oseledets--Rakhuba--Uschmajew 2023 | general alternating/SOR mechanism | no K1 CP object | no | abstract quotient route, not K1 kernel=tangent certificate |
| Chen--Li--Lu 2020 | tensor-ring ALS, not CP | positive-loss landscape analogue | different bond dimension | different parametrization and one-loop theorem |
| Hu--Iwen--Needell--Wang 2025 | CP-AltLS lineage | exact component recovery, not constant positive loss | fitted-rank regime | no nonisolated obstruction manifold |
| Hu--Ye 2026 | nonlinear least squares on smooth varieties | generically avoids troublesome singular images | no | no frozen CP sequential Jacobian |

The closest reusable theorem mechanism remains the semidefinite-Hessian
quotient analysis of Oseledets--Rakhuba--Uschmajew. Its key hypothesis
`ker H = tangent redundancy` is precisely the nonstandard K1 obligation proved
from the Walsh coordinate cells, so invoking it does not make the K1 result a
verbatim specialization. This is a residual-difference finding, not novelty
credit.
