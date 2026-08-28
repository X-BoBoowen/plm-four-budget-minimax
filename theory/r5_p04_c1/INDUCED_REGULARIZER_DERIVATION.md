# Independent Induced-Regularizer Derivation

Status: C1 independent derivation; the frozen F0 proof is unchanged.  
Scope: unrestricted factor geometry first; simplex restrictions are handled in
`SIMPLEX_CONSTRAINT_ANALYSIS.md`.

## 1. Dimensions and contrast reduction

Write `V=V_S`, let `A in R^{d x E}`, `K in R^{r x E}`, and set

`W=A K^T in R^{d x r}`.

For symmetric `V^{1/2}` define `B=V^{1/2}K in R^{r x E}`. Then the correct
orientation is

`W V^{1/2}=A K^T V^{1/2}=A B^T`.

Let `p=E-1` and choose `H in R^{E x p}` with `H^T H=I_p`,
`H^T 1_E=0`, and `H H^T=I_E-1_E1_E^T/E`. The frozen contrasts are exactly

`A=\tilde A H^T`, `K=\tilde K H^T`,

where `\tilde A=A H` and `\tilde K=K H`. Hence

`W V^{1/2}=\tilde A \tilde B^T`,
`\tilde B=V^{1/2}\tilde K`,

and Frobenius norms are preserved. The contrast constraints therefore reduce
factor width from `E` to `p=E-1`; they do not change the variational constant.

## 2. Positive-definite `V`, `lambda>0`

For fixed `W`, put `X=W V^{1/2}` and `alpha=mu/2`, `beta=lambda`. Because
`V` is invertible, fixing `W` is equivalent to fixing `X`. If
`rank(W)=rank(X)>p`, no contrast factorization exists and the fixed-`W`
infimum is `+infinity`.

If `rank(X)<=p`, every factorization `X=\tilde A\tilde B^T` obeys

`||X||_* <= ||\tilde A||_F ||\tilde B||_F`

and

`alpha||\tilde A||_F^2+beta||\tilde B||_F^2
 >=2 sqrt(alpha beta)||\tilde A||_F||\tilde B||_F
 >=sqrt(2 mu lambda)||X||_*`.

For a compact SVD `X=U D Q^T` of rank `s<=p`, take any
`R in R^{s x p}` satisfying `R R^T=I_s` and set

`\tilde A=(2 lambda/mu)^{1/4} U D^{1/2}R`,

`\tilde B=(mu/(2 lambda))^{1/4} Q D^{1/2}R`.

Their product is `X`, both inequalities are equalities, and
`\tilde K=V^{-1/2}\tilde B`. Consequently

`inf_{A K^T=W, A1=K1=0}
 [(mu/2)||A||_F^2+lambda Tr(K^T V K)]
 =sqrt(2 mu lambda)||W V^{1/2}||_*`

exactly when `rank(W)<=E-1`; it is `+infinity` otherwise. This verifies both
the proposed constant and the right multiplication by `V^{1/2}`.

## 3. Attainment and nonuniqueness

For positive-definite `V` and `lambda>0`, every representable `W` attains the
infimum. Minimum factors are balanced in the weighted sense

`(mu/2)||A||_F^2=lambda||V^{1/2}K||_F^2`

and align their nonzero singular subspaces with those of `W V^{1/2}`.
Repeated singular values permit rotations inside their singular subspaces;
the row-isometry `R` permits unused contrast coordinates. Mapping through
`H` gives further orthogonal contrast-coordinate descriptions.

Only expert permutations preserve the original coordinatewise simplex for
all gates. General orthogonal rotations in `1_E^perp` are gauges of the
unconstrained factorization, not symmetries of the constrained gate polytope.

At `lambda=0`, the displayed value has the correct infimum `0` for every
representable `W`, obtained by scaling `A` down and `K` up, but it is not
attained for `W!=0`. Thus the positive-`lambda` attainment statement cannot
be silently extended to zero.

## 4. Induced convex problem when rank is nonbinding

The population task loss depends on the factors only through `W`:

`E||Y-W phi||^2
 =E||Y||^2-2<C,W>+Tr(W Sigma W^T)`.

When `rank(W)<=E-1` is nonbinding and the simplex is removed, profiling the
factor penalty produces

`F_lambda(W)=E||Y||^2-2<C,W>+Tr(W Sigma W^T)
 +tau||W V^{1/2}||_*`,

where `tau=sqrt(2 mu lambda)`. This is a convex trace-norm regression with a
right-hand weight. The finite-expert problem is its rank-constrained
factorization, and the simplex-feasible model is a further restricted
factorization.

## 5. Mathematical verdict from the derivation

The positive-definite factor identity is not MoE-specific: after the exact
change of variables it is the Frobenius-factor variational formula for a
weighted nuclear norm. Whether the frozen stack has a distinct contribution
must therefore come from constraints, singular behavior, scope semantics, or
a theorem not supplied by this standard variational step; it cannot come from
the constant or matrix orientation above.

