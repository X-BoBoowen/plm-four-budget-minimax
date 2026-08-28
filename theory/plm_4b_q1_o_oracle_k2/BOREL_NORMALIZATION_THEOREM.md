# Borel Normalization Theorem

Status: `PROVED UNDER THE FROZEN M1 INTERFACE`.

Write `P_1=P_{n,1}` and

\[
r_T(a)=P_1(Ta)-1.
\]

## Theorem

For every realized finite sample and every `a in R^n`,

\[
H_\mu(a)<\infty\quad\Longleftrightarrow\quad r_T(a)=0.
\tag{1}
\]

If `T_{1:n}` is nonzero, the frozen M1 rule defines a Borel
`tau_n`-approximate optimizer `hat a` satisfying `P_1(T hat a)=1` exactly.
If `T_{1:n}=0`, the normalization hyperplane is empty and the registered
zero fallback is Borel.

## Proof of the effective-domain identity

Because `0 in Delta G_mu`, setting `f=0` gives

\[
H_\mu(a)\ge\sup_{\gamma\in\mathbb R}|\gamma r_T(a)|.
\]

The right side is infinite when `r_T(a) != 0`.  Conversely, if `r_T(a)=0`,
then for every represented `f`,

\[
\Phi_\mu(f,\gamma,a)=|P_1(fa)|-P_1f^2,
\]

independently of `gamma`.  The frozen envelope gives

\[
|P_1(fa)|\le 2B_0 P_1|a|<\infty,
\]

uniformly over the represented difference class.  Hence the supremum is
finite.  This proves (1), including both directions and without an
approximate normalization remainder.

## Borel objective

On the normalization hyperplane,

\[
H_\mu(a)=\sup_{k\ge1}\{|P_1(f_k a)|-P_1f_k^2\},
\tag{2}
\]

where `(f_k)` is the frozen countable M1 difference enumeration.  Every
term in (2) is jointly Borel in the sample and `a`; a countable supremum is
Borel.  Off the hyperplane the extended objective is `+infinity`, and the
hyperplane itself is a Borel set.  Thus the extended objective is Borel.

Moreover,

\[
|H_\mu(a)-H_\mu(a')|
\le \sup_k|P_1\{f_k(a-a')\}|
\le 2B_0\|a-a'\|_n.
\tag{3}
\]

It is therefore finite and Lipschitz on the hyperplane.  Since
`lambda_O>0`, the quadratic objective is continuous and coercive there.
Its infimum is finite; attainment follows as well, although the frozen
approximate selector does not rely on attainment.

The Borel parameterization and first-within-tolerance selection are proved
in `HYPERPLANE_PARAMETERIZATION.md`.  They complete the first fatal gate.

## All-zero treatment event

The model gives

\[
E T^2=E\pi_0(X)^2+E u^2\ge v_-,\qquad |T|\le B_0.
\]

Thus `P(T != 0)>=v_-/B_0^2=:p_*`, and independence yields

\[
P(T_1=\cdots=T_n=0)\le(1-p_*)^n\le e^{-p_*n}.
\tag{4}
\]

The zero fallback contribution after clipping is at most `3e^{-p_*n}`.
On the oracle-denominator good event the all-zero sample is impossible, so
the fallback never fires there.

