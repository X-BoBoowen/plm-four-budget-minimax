# One-parameter orbit-envelope derivation

## The two-orbit cell

Write `N=n^2a`.  Continuing the inherited active tuple `(1,2)`, equality
`L_{n,1}=L_{n,2}` and normalization give

\[
 u={2an^2-3\over an(2an^2-3an+3a-2)},\qquad
 v={n-3\over an(n+1)(2an^2-3an+3a-2)}, \tag{1}
\]

and

\[
 c=L_{n,1}=L_{n,2}
 ={a^2n^4-3a^2n^3+4an-2\over
 an^3(2an^2-3an+3a-2)}. \tag{2}
\]

Every other orbit has the exact residual

\[
 L_{n,s}-c=
 -{(s-1)(s-2)(2an-1)\over
 an^3(2an^2-3an+3a-2)}. \tag{3}
\]

The matching two-orbit primal total on `s=1` is

\[
 x={2b(n-2)-(n-1)(2-N)^2\over
 (n-1)(2N-3)+b(n-3)}, \tag{4}
\]

and the `s=2` total is `1-x`.  Thus (1)--(4), together with positivity,
solve the complete `(1,2)` cell of the one-parameter envelope.  Outside this
cell no global formula for the whole `a` interval is claimed or needed.

## Result-blind formula selection

The base point has `N_4=48/25`.  The constant continuation is the degree-zero
attempt, but exact exploration rejects it at `n=13`: its second primal weight
is `-288/75575` and its strict-gap residual is `-229/3627600`.  The next
lowest nonconstant deficiency ansatz is

\[
 2-N_n={\kappa\over n+1}.
\]

Exact recovery at `n=4` fixes `kappa=2/5`, hence the single promoted formula

\[
 N_n={2(5n+4)\over5(n+1)},\qquad
 a_n={2(5n+4)\over5n^2(n+1)},\qquad
 b_n={5n^2-5n-8\over5n(n+1)}. \tag{5}
\]

It uses two primal orbit types, preserves the A0 active tuple, and has the
lowest algebraic degree among the exact continuations considered before
promotion.  It passed exact formula exploration for `4<=n<=64`; no second
general candidate was promoted.

## Substitution

Let

\[
 D_n=5n^3-12n^2+3n+12.
\]

Substituting (5) into (1)--(4) yields

\[
 x_{1,n}={25n^4-50n^3-67n^2+92n+80\over5(n+1)D_n},
\]

\[
 x_{2,n}={(n-1)(3n+5)(5n+4)\over5(n+1)D_n},
\]

\[
 u_n={5n^3(n+1)(5n+1)\over4(5n+4)D_n},\qquad
 v_n={25n^3(n-3)(n+1)\over4(5n+4)D_n}, \tag{6}
\]

\[
 c_n={25n^3-20n^2-53n-16\over2(5n+4)D_n}. \tag{7}
\]

The general every-orbit residual becomes

\[
 L_{n,s}-c_n=
 {5(n+1)(s-1)(s-2)(5n^2-15n-16)\over
 4(5n+4)D_n}. \tag{8}
\]

The factors in (5)--(8) are audited in the parametric certificate file.
