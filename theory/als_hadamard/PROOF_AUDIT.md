# ALS-HADAMARD-K1 proof audit

## Claim ledger

| ID | Claim | Evidence | Status |
|---|---|---|---|
| A1 | each Walsh block reconstructs `D_b` | two character-completeness sums | exact proved |
| A2 | relative loss is `1/sqrt(2)` | orthogonal diagonal-residual count | exact proved |
| A3 | ordered Grams are `I,b^-1 I,b^-1 I` | within/cross-block inner products | exact proved |
| A4 | all three sequential updates are fixed and unique | three numerators plus positive Gram spectra | exact proved |
| A5 | `k/(r log_2 r)->L/2`, `k=o(r^2)` | closed arithmetic | exact proved; arbitrary-real coefficient qualified |
| M1 | local blockwise fixed manifold exists | invertible square pair design and graph map | exact proved |
| M2 | tangent is exhaustive | coordinate-pattern injectivity plus within-block graph | exact proved |
| J1 | Hessian is `DF^*DF` | missing residual orthogonal to every second derivative | exact proved |
| J2 | full Jacobian is an idempotent projection onto tangent | exhaustive Walsh coordinate cells and ordered solves | exact proved |
| J3 | spectrum is only `1` and `0` with stated multiplicities | rank/tangent count and idempotence | exact proved |
| N1 | fixed manifold is normally attracting | all transverse multipliers zero; no extra center/Jordan | certified local normal-spectrum classification |
| D1 | complete sequential map is smooth on `U_seq` | strict singular-value inequalities for successive designs | exact open-domain certificate |
| D2 | simple Euclidean input conditioning | `rho_0` pair-design perturbation and Weyl bounds | certified for input Grams only |
| B1 | forward-invariant nonlinear basin | invariant tube and nonlinear quotient constants absent | not proved |
| T1 | random-init/random-tensor transfer | no probability or persistence theorem | not proved |

## 1. Dimension audit

- `P,Q,R` each have shape `r x k`; total parameter dimension is `3rk`.
- Each Khatri--Rao design has shape `r^2 x k` and each Gram has shape
  `k x k`.
- Per source block, `Q_u odot R_u` is `b^2 x b^2`; the represented block
  tensor has `b^3` coordinates.
- The graph variables `(Q_u,R_u)` contribute `2b^3` dimensions per block,
  hence `dim M=2 ell b^3`.
- The image of `DF_*` has `ell b^3` all-in-block coordinates and
  `3 ell b^2(r-b)` two-in-block coordinates, for rank
  `ell b^2(3r-2b)`.
- The identity
  `3rk=2 ell b^3+ell b^2(3r-2b)` follows from `r=2 ell b` and
  `k=ell b^2`; no parameter direction is uncounted.

At `b=4,L=4`, `(ell,s,r,k)=(2,8,16,32)`: parameter dimension `1536`,
tangent dimension `256`, normal dimension `1280`.

## 2. Independent reconstruction audit

The coordinate proof uses
`sum_a h_a(x)h_a(y)=1{x=y}` twice. The independent normal-equation proof
uses the three complete pair-design Grams and the three mode contractions.
Neither fixedness nor the loss calculation is inferred from the Jacobian.

## 3. Analytic Jacobian versus finite instance

The derivative of `X^+=T_(mode)K(K^T K)^(-1)` is derived by differentiating
the numerator, Gram, and inverse, then composing in the exact
`P->Q->R` order. It is not automatic differentiation. At `b=4,L=4`, three
central finite differences agree below `2e-7`, and applying the analytic map
twice agrees with once below `2e-11`. These floating checks test the
implementation only; the all-`b` spectrum comes from the exact cell proof.

## 4. Single-block and multiblock audit

The `b=4` single-block algebra is isolated before embedding: character
completeness, all three `16 x 16` pair designs, the `64`-coordinate tensor
cell, and the scalar three-mode Jacobian cell are checked without using block
orthogonality. The full `b=4,L=4` instance has two blocks. Cross-block Grams
vanish exactly, while support-changing derivatives occupy oriented
two-in-one-block coordinate cells. Thus the multiblock conclusion is not an
unchecked replication of the single-block calculation.

## 5. Symmetry audit

- Two continuous reciprocal scalings per column lie in `M` and are fixed by
  the Jacobian.
- Column permutations and sign reallocations are discrete equivalent copies,
  not tangent dimensions.
- Simultaneous relabelings of Walsh characters or support blocks are discrete
  copies.
- The remaining `2 ell b^3-2k` tangent dimensions are genuine local exact
  refactorizations, not silently called gauge.
- General `GL(k)` mixing is not a CP symmetry and is not removed.

## 6. Gram-equality and domain-boundary audit

At the point, the exact Gram minima are `1,1/b,1/b`, strictly inside the
full-rank domain. The radius `rho_0=1/[16sqrt(bk)]` certifies lower bounds on
the three input Grams. The complete sequential map is certified on `U_seq`,
defined by lower bounds on the actual successive `P`, `Q`, and `R` pair
designs. K1 does not confuse this open domain with a forward-invariant ball
and does not report the largest Euclidean distance to the sequential-Gram
boundary.

## 7. Tangent/normal misclassification attack

Within a block, the `dP` map is an isomorphism onto the entire block tensor
cell, so arbitrary `(dQ,dR)` have one and only one canceling `dP`. Outside a
block, the three modes land in disjoint oriented coordinate cells and their
pair maps are injective. Therefore no support-changing cancellation joins
`ker DF_*`. The resulting kernel is the tangent of an independently
constructed fixed graph; it is not defined from the unit eigenspace.

## 8. Nonnormal and Jordan audit

The Jacobian is oblique and can have one-step operator norm at least
`sqrt(1+2/b)>1`. Exact idempotence `J_*^2=J_*` prevents repeated linear
amplification and makes the minimal polynomial divide `x(x-1)`. Hence both
eigenvalues are semisimple and there is no hidden Jordan chain. Nonnormality
remains a nonlinear-tube risk, not an omitted spectral instability.

## 9. Higher-order missing-coordinate audit

A single missing-row perturbation appears at first order in a two-in-one-block
cell and is killed by its mode update. A desired missing diagonal formed by
perturbing all three factors appears only cubically, whereas the one-varied-
mode cross terms impose a positive quadratic cost. Since no missing direction
lies in `ker DF_*`, there is no first-order cancellation that turns this into
an unexplained center direction. K1 does not claim that this order comparison
alone supplies a global barrier or basin.

## 10. Exact, certified, and floating evidence separation

- **Exact:** A1--A5, fixed graph, tangent/kernel equality, Hessian identity,
  cell decomposition, idempotence, spectrum, and multiplicities.
- **Certified inequality:** input-Gram bounds at `rho_0` and sequential-Gram
  bounds on the explicitly defined `U_seq`.
- **Floating diagnostic:** finite-difference agreement and four short
  perturbation trajectories.
- **Not evidence:** search non-hits, solver success, and absence of an observed
  escaping trajectory.

## 11. Assumption used at proof step

| Proof step | Essential assumption |
|---|---|
| A1/A3 | normalized Walsh character completeness and pointwise closure |
| A2/Hessian residual cancellation | exact half-support zeros and orthogonal diagonal target |
| A4/Jacobian | unregularized unique normal-equation solves in frozen order |
| manifold graph | square invertible within-block `Q_u odot R_u` |
| tangent exhaustion | disjoint support blocks and full pair-design rank |
| A5 | `b=4^m`, fixed integer `L|b`, `ell=2^(b/L)` |
| differentiability | membership in sequential full-rank domain `U_seq` |
| normal-spectrum statement | exact orthogonal-core construction; no Gaussian perturbation |

No normalization, pseudoinverse, regularizer, random model, hidden oracle, or
modified support was added.

## 12. Circularity and Reviewer-2 verdict

Fixedness is derived before stability. The tangent is derived from an explicit
fixed graph and independently matched to `ker DF_*`; normal attraction is then
read from the complete Jacobian. The strongest reject-level objection is that
this is a highly structured orthogonal-core mechanism with no certified
nonlinear basin, random-initialization mass, or random-tensor persistence. It
therefore clears only the frozen structural-signal terminal, not a lower bound,
Idea, Program, theorem program, or paper bar.

## Where a wrong stability theorem would most likely fail

For the exact *base-point normal-spectrum* theorem, the most plausible failure
would be an omitted overlap in the tangent/cell decomposition, equivalently an
error in the claim that the ordered Jacobian is a projection on every
parameter coordinate. The independent dimension identity, multiblock
orientation audit, idempotence test, and finite-difference check directly
target that possibility; Gram singularity and gauge deletion are less
plausible because their spectra and curves are explicit.

For any stronger *nonlinear attractor or basin* theorem, the dominant failure
location is instead the nonlinear remainder: failure of forward invariance,
dimension-dependent oblique-projection constants, or uncontrolled tangential
drift. K1 deliberately does not assert that theorem. Thus no unsupported basin
claim is being protected by the exact linear classification.
