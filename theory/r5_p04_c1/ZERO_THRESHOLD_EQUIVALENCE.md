# Zero-Threshold Equivalence

Status: independent convex-dual calculation.

## 1. Convex relaxation

For positive-definite `V` and a nonbinding rank budget, factor profiling gives

`F(W)=const-2<C,W>+Tr(W Sigma W^T)+tau||W V^{1/2}||_*`,

where `tau=sqrt(2mu lambda)`. Because `Sigma` is positive definite, the smooth
quadratic part is strictly convex in `W`.

The gradient of the smooth part at zero is `-2C`.

## 2. Weighted nuclear-norm dual

For `R(W)=||W V^{1/2}||_*`, invertibility of `V` and trace/operator duality
give

`R^circ(Z)=||Z V^{-1/2}||_op`.

Therefore `W=0` is optimal exactly when

`R^circ(2C)<=tau`, i.e.

`2||C V^{-1/2}||_op<=sqrt(2mu lambda)`.

Squaring both nonnegative sides gives

`4 lambda_max(V^{-1/2}C^T C V^{-1/2})<=2mu lambda`,

or

`lambda>=(2/mu)rho(M,V)` with `M=C^T C`.

Every coefficient matches the frozen `lambda_c`; no normalization is left
unaccounted for.

## 3. Singular case

For singular `V`, the weighted penalty is a seminorm. Its polar is finite at
`2C` only if `C(I-VV^dagger)=0`. If this range condition fails, zero cannot be
optimal for any finite `tau`, yielding `lambda_c=+infinity`. If it holds, the
condition becomes

`2||C V^{dagger/2}||_op<=sqrt(2mu lambda)`,

which is the frozen extended generalized-eigenvalue threshold.

## 4. Rank and simplex transfer

The convex problem is a relaxation of the finite-expert simplex model.
Zero-optimality in the relaxation is sufficient in the restricted model.
Failure of the KKT condition is witnessed by a rank-one matrix, and its
balanced factors can be chosen with arbitrarily small `K`; hence `E>=2` and
the interior simplex supply necessity. The rank constraint and simplex do not
change the zero threshold.

## 5. Equality and task-active strictness

At `lambda=lambda_c`, the subgradient inequality is non-strict but the
positive-definite `Sigma` quadratic makes `F` strictly convex. Thus `W=0` is
the unique prediction matrix in the convex problem, even at equality. In the
factor problem, ties can remain only through objective-invisible gates/factor
gauges with zero prediction and zero regularization; the frozen quotient
removes them. Every task-active nonzero prediction is strict.

## 6. Verdict

`T3 IS EXACTLY A STANDARD INDUCED-NUCLEAR-NORM ZERO-SOLUTION CONDITION`.

The equivalence is coefficient-exact for positive-definite `V`, extends by
the standard quotient/polar rule to the frozen singular threshold, and
transfers to finite experts/simplex constraints through a relaxation for
sufficiency and an interior rank-one witness for necessity. The frozen T3 is
mathematically correct, but its collapse boundary is not a new convex
regularization mechanism.

