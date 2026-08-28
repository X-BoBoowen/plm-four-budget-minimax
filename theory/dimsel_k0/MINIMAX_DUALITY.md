# Four-category minimax and covariance domination

## Interior theorem

Fix `p_i>0`, `sum_i p_i=1`, and set
`A_q=(q-p)(q-p)^T` for the 20 legal denominator-three count means.  Then
`M=diag(p)-pp^T` is positive definite: it is the covariance of the three
nonreference indicators, and its determinant is `p_0p_1p_2p_3>0`.

Define

\[
 V_3(p)=\max_{G\succeq0,\operatorname{tr}(GM)=1}
         \min_q\operatorname{tr}(GA_q).
\]

Then

\[
 V_3(p)=\min_{\alpha\in\Delta_{20}}
 \lambda_{\max}\!\left(M^{-1/2}
 [\sum_q\alpha_qA_q]M^{-1/2}\right). \tag{1}
\]

Both extrema are attained.

## Compactness and minimax proof

The congruence `H=M^{1/2}GM^{1/2}` is a bijection from the normalized
`G`-domain onto

\[
 \mathcal H=\{H\succeq0:\operatorname{tr}H=1\},
\]

which is convex and compact.  Put `B_q=M^{-1/2}A_qM^{-1/2}`.  Since a linear
function on a finite simplex attains its minimum at a vertex,

\[
 \min_q\operatorname{tr}(HB_q)=
 \min_{\alpha\in\Delta_{20}}\sum_q\alpha_q\operatorname{tr}(HB_q).
\]

The payoff is continuous and bilinear on two compact convex sets.  The
finite-dimensional minimax theorem exchanges max and min.  For every
symmetric `S`,
`max_{H>=0,tr H=1} tr(HS)=lambda_max(S)`, proving (1).  Equivalently, the
original normalized `G` set is compact because
`tr(G)<=1/lambda_min(M)`.

## Exact CD4 equivalence

Equation (1) is at most `c` exactly when some probability vector `alpha`
satisfies

\[
 \sum_q\alpha_qA_q\preceq cM. \tag{2}
\]

This follows by congruencing the normalized inequality by `M^{1/2}`.  Hence
`V_3(p)<=1/5` is equivalent to (CD4).  The left side in (2) is the second
moment around the target `p`; it need not be a covariance because the count
law need not be unbiased.

## Primal/dual witness schema

The common value is the optimum of

\[
\begin{array}{ll}
\text{maximize}_{H,t}&t\\
\text{subject to}&H\succeq0,\ \operatorname{tr}H=1,\\
&\operatorname{tr}(HB_q)\ge t\quad(20\text{ constraints}),
\end{array}
\]

and

\[
\begin{array}{ll}
\text{minimize}_{\alpha,z}&z\\
\text{subject to}&\alpha\ge0,\ \sum_q\alpha_q=1,\\
&\sum_q\alpha_qB_q\preceq zI.
\end{array}
\]

For rational data the authoritative audit remains in the original
coordinates: verify `G>=0`, `tr(GM)=1`, all 20 primal inequalities, all
weights and their sum, and `zM-sum alpha_q A_q>=0` by exact principal minors.
Floating solver status is not a certificate.

## Caratheodory audit

Vectorizing `Sym_3` gives six coordinates.  A moment in
`conv{A_q:q in Gamma}` therefore admits a representation using at most seven
count vectors.  This is the safe uniform bound.  At the uniform mass vector,
exact rational row reduction of the 20 vectorized moment matrices gives
affine dimension six, so the ambient argument cannot be compressed to four.
Special charts may use fewer counts, but not by dimension counting alone.

## Faces

On a proper mass face, delete every zero category and every count that uses
it.  Apply the same theorem in the active edge coordinates, where the
categorical covariance is positive definite.  The audited results for at most
three active categories give the required one-fifth bound.  Writing (1) with
the unreduced singular `M` would be both analytically and semantically wrong.

## Credit boundary

This finite-dimensional minimax argument is routine and receives no novelty
credit.  The nonstandard content is the continuum-valid exact construction
of an `alpha` in (2).

