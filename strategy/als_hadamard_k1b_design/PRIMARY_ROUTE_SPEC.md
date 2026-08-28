# K1B primary-route specification

**Only permitted future positive route:**

`adapted quotient coordinates -> rational-map second-order bound -> invariant tube -> summable tangential drift`.

This is a dependency design, not a proof. No second positive route may be
substituted after an adverse result.

## Dependency graph

`R1 chart -> R2 retraction -> R3 splitting -> R4 Gram margins -> R5 C1 deviation -> R6 normal remainder -> R7 tangent drift -> R8 patch control -> R9 invariance -> R10 convergence/gap`.

The patch-closure obligation in R2/R8 is an early terminal gate. Later bounds
cannot compensate for it.

## R1. Balanced chart

- **Input lemma:** local nonzero columns with unique reference matching.
- **Required output:** a smooth canonicalization map and inequalities
  `K_ch^(-1)d_quotient <= ||delta x_bal||_* <= K_ch d_quotient`, with
  `K_ch<=A_L(rbk)^c` and displayed `A_L,c`.
- **Constant dependence:** column-norm ratios, matching margin, `b`, and at
  most explicit polynomial factors in `ell,r,k`.
- **Fatal failure:** chart conditioning is super-polynomial, or a legitimate
  tangent direction other than the `2k` scaling directions is removed.
- **Independent audit:** count quotient dimension, differentiate the balancing
  formula, and test equivariance symbolically on paper.
- **Route consequence:** fatal; no quotient radius can then be interpreted.

## R2. Retraction and patch closure

- **Input lemma:** R1 and the exact block graph `P=g(Q_in,R_in)`.
- **Required output:** a noncircular `pi` with `pi|M_0=id`,
  `Dpi_*=J_*` in quotient coordinates, polynomial derivative bounds, and one
  legal certificate that prevents projected points from leaving `M_0` for
  every point of the uniform tube.
- **Constant dependence:** inverse pair-design margins and chart constants.
- **Fatal failure:** only `pi_0` is available and has uncontrolled boundary
  drift; `pi` is defined by the eventual trajectory limit; or a stable
  foliation must be assumed rather than constructed.
- **Independent audit:** verify the formula uses current coordinates only;
  compare raw coordinate pivots with the exact K1-R1 range/kernel basis; audit
  every boundary quantifier.
- **Route consequence:** fatal. This is the first currently unresolved design
  implication.

## R3. Adapted splitting and obliqueness

- **Input lemma:** R2 and the exact base splitting
  `T_*M direct-sum ker J_*`.
- **Required output:** projectors `P_T(y),P_N(y)` on the patch with
  `||P_T||,||P_N||<=A_L(rbk)^c` and a polynomial angle lower bound.
- **Constant dependence:** `K_ch`, `Dpi`, block conditioning, and the number of
  blocks expressed through `r,b,k`.
- **Fatal failure:** projection norm or inverse angle grows faster than every
  polynomial, even if each fixed-dimensional angle is nonzero.
- **Independent audit:** separate block-supported, cross-block, and
  missing-support cells; do not infer a uniform bound from the base spectrum.
- **Route consequence:** fatal to an inverse-polynomial tube.

## R4. Sequential Gram and rational-inverse margins

- **Input lemma:** R1--R3 and the exact base Gram spectra
  `1,1/b,1/b`.
- **Required output:** explicit lower bounds for the actual `P`, then `Q`, then
  `R` sequential designs throughout the proposed tube, plus first- and
  second-inverse derivative bounds of polynomial size.
- **Constant dependence:** powers of `b` from inverse Grams, chart constants,
  and explicit `k,r` norm factors.
- **Fatal failure:** only input Grams are controlled; an intermediate update
  can approach singularity; or inverse derivatives require a super-polynomial
  constant.
- **Independent audit:** write all three intermediate designs separately and
  check their domains in update order.
- **Route consequence:** fatal because `Phi` would not be defined along the
  asserted trajectory.

## R5. Quantitative `C1` deviation

- **Input lemma:** R3--R4 and rational formulas for the three updates.
- **Required output:** for `y=pi(x)`,
  `||DPhi(x)-Dpi(y)||_* <= P_1(r,b,k)||x-y||_*`, with a fully displayed
  polynomial `P_1`.
- **Constant dependence:** R3 projector norms and R4 inverse-Gram derivatives.
- **Fatal failure:** use of “by continuity” without a polynomial, automatic
  differentiation as proof, or a coefficient exponential in `ell` after
  conversion to native dimensions.
- **Independent audit:** trace each product/inverse derivative and retain
  separate per-update constants.
- **Route consequence:** fatal to quantified nonlinear attraction.

## R6. Normal quadratic remainder

- **Input lemma:** R2, R3, and R5, together with `DPhi(y)P_N(y)=0` if that
  identity has been certified on the patch.
- **Required output:**
  `||P_N(pi(Phi(x)))(Phi(x)-pi(Phi(x)))||_* <= P_2(r,b,k)||z(x)||_*^2`.
- **Constant dependence:** `P_1`, retraction curvature, and projector
  derivatives, all explicit polynomials.
- **Fatal failure:** a surviving first-order normal term, an unproved extension
  of the base identity to the patch, or a super-polynomial `P_2`.
- **Independent audit:** compare the symbolic second-order coefficient with
  the one allowed `b=4,L=4` exact audit only if execution is later authorized.
- **Route consequence:** a first-order contraction with an inverse-polynomial
  gap may replace the quadratic output; anything weaker kills terminal 6.

## R7. Tangential deposition

- **Input lemma:** R2--R6.
- **Required output:**
  `d_M(pi(Phi(x)),pi(x)) <= P_3(r,b,k)||z(x)||_*^2`, or another bound whose
  series is explicitly summable under R6.
- **Constant dependence:** obliqueness, `Dpi`, retraction curvature, and
  `P_1,P_2`.
- **Fatal failure:** a nonzero first-order drift on an adapted normal vector,
  or a drift bound whose sum is not below the available patch margin.
- **Independent audit:** attack mixed tangent-normal inputs and distinguish
  Euclidean deposition from quotient deposition.
- **Route consequence:** fatal to convergence to a point and patch retention.

## R8. Summation and patch retention

- **Input lemma:** R6--R7 and the R2 patch-closure certificate.
- **Required output:** a closed bound on `sum_t d_M(y_{t+1},y_t)` and proof
  that every permitted initial `y_0` remains in the same `M_0`.
- **Constant dependence:** the explicit contraction recurrence, `P_2,P_3`,
  and a uniform geometric margin.
- **Fatal failure:** an inner/outer-patch substitution, boundary taper, or an
  initial-condition-dependent radius below the common inverse-polynomial
  gate.
- **Independent audit:** quantify the worst initial projected point, including
  points on or arbitrarily close to every patch boundary.
- **Route consequence:** fatal under the frozen theorem quantifier.

## R9. Forward-invariant tube

- **Input lemma:** R4, R6, and R8.
- **Required output:** choose an explicit
  `rho>=(rbk)^(-C_L)` satisfying every Gram, chart, remainder, and drift
  inequality; prove `Phi(T_rho) subseteq T_rho`.
- **Constant dependence:** the maximum of all displayed polynomial exponents,
  with no hidden dimension-dependent threshold.
- **Fatal failure:** radius is unknown, exponentially small, or certified only
  for one sweep.
- **Independent audit:** a single inequality ledger must show which constraint
  determines `rho`.
- **Route consequence:** fatal to terminal 6.

## R10. Limit and objective separation

- **Input lemma:** R8--R9 and a polynomial Lipschitz bound for the CP map on
  the balanced tube.
- **Required output:** all-path existence, Cauchy convergence of the tangent
  coordinate, normal convergence, `x_t->x_infinity in M_0`, and relative
  residual at least `1/3` for all `t`.
- **Constant dependence:** tube bounds, factor norms, and `||T_r||_F=sqrt(r)`.
- **Fatal failure:** only objective monotonicity, only convergence to the set,
  or loss separation only at the limit.
- **Independent audit:** bound `||F(x)-F(pi(x))||_F` on the whole tube and
  audit every intermediate sweep.
- **Route consequence:** fatal to terminal 6.

## Route disposition

R3--R10 form one coherent quantitative rational-map program once a legal R2
object exists. At design time, R2/R8 cannot satisfy the uniform-patch
quantifier without an additional invariant-phase or boundary mechanism. The
route is therefore specified but not recommended for execution.

