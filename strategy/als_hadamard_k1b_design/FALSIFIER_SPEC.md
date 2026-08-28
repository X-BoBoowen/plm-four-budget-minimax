# K1B hostile falsifier specification

**Status:** `DESIGN ONLY — NO PERTURBATION SEARCH OR TRAJECTORY RUN PERFORMED`.

## 1. Unique hostile question

Can oblique first-sweep deposition or nonlinear tangent-normal coupling
destroy every inverse-polynomial forward-invariant tube compatible with the
frozen quotient, update order, and fixed manifold?

The falsifier does not search for an alternative fixed point or modify ALS.

## 2. Six analytic attack families

| Family | Frozen perturbation form | Primary attacked obligation | Required certificate |
|---|---|---|---|
| F1 pure normal | `x_epsilon=y+epsilon n`, `n` in the certified adapted complement | normal quadratic/linear contraction | exact leading nonzero coefficient or certified inequality |
| F2 tangent plus normal | `x_epsilon=y+delta tau+epsilon n` with `tau in T_yM` | mixed deposition and summable drift | symbolic mixed coefficient with quantified scaling |
| F3 cross-block normal | vary a row in a different source block while preserving the balanced chart | oriented-cell decoupling away from the base | exact/certified two-sweep distance or Gram-margin violation |
| F4 missing-support joint | coordinated perturbations in all three missing-half rows | higher-order creation of missing diagonal mass and cross terms | exact leading-order expansion, not a numerical non-hit |
| F5 Gram-smallest direction | align a perturbation with the least singular vector of one actual sequential design | all-path rational-map domain | certified route to a sequential Gram boundary |
| F6 extreme scaling but quotient-small | move along large raw scaling representatives plus a small quotient-normal perturbation | gauge conditioning and artificial radius inflation | quotient-invariant certificate of super-polynomial projector/remainder growth |

The six families are preregistered conceptually. If computation were later
authorized, they would be grouped into only three computational classes:
`F1+F2`, `F3+F4`, and `F5+F6`, respecting the compute cap.

## 3. Death evidence

Any one of the following, proved exactly or with a certified bound, kills the
positive tube target:

1. a family defined for arbitrarily small rational `epsilon` such that
   `d(Phi^2(x_epsilon),M)>d(x_epsilon,M)`;
2. a first-order tangential increment whose series cannot be summable under
   the strongest certified normal recurrence;
3. a proof that every inverse-polynomial uniform tube contains an orbit
   reaching a sequential Gram boundary;
4. a lower bound showing the adapted projection norm grows faster than any
   polynomial in `r,b,k`;
5. a certified second-order coefficient whose `ell` dependence remains
   super-polynomial after rewriting in `r,b,k`, forcing
   `rho<(rbk)^(-C)` for every fixed `C`;
6. a point in every admissible tube where the relative objective residual
   drops below `1/3`.

An escape must be non-gauge and must use the original `P->Q->R` map. Solver
failure, timeout, a floating positive Lyapunov exponent, or failure to find a
witness is not death evidence.

## 4. Patch-boundary falsifier

Before any Taylor search, attack the theorem quantifier itself. For the
explicit graph retraction `pi_0`, determine whether a nonzero second-order
tangential deposition can point outward at a boundary point of any proposed
uniformly conditioned local patch. A certified outward family kills that
patch. Absence of such a family in a finite audit does not provide an
invariant retraction.

This attack is logically prior to coefficient optimization: no local
remainder constant repairs an invalid “all points in the patch” invariant
quantifier.

## 5. Evidence labels

- **Exact:** symbolic rational coefficient or identity with finite reduction
  proved.
- **Certified:** interval/rational upper or lower bound with an explicit error
  model.
- **Heuristic:** high-precision trajectory or ordinary floating estimate.

Only the first two can trigger terminals 3 or 5. A heuristic may direct a
proof audit but earns no mathematical conclusion.

