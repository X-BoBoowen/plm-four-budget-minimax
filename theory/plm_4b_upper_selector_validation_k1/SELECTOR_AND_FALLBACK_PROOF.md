# Selector, Zero-Sample Branch, Clipping, Fallback, and Q1 Proof

## One globally defined branch system

Fix `rho`, public `n,(a,s,b,t),Gamma`, and the frozen constants from the DAG.
Define `x=a+s`, `y=b+t`, `bar s=C_rad(s vee h_n)`, and
`bar t=C_rad(t vee h_n)`. Define both positive branch tunings on every cell:

\[
 d_\pi=\min\{B_\pi,8(y+\bar s+\rho_n)\},\quad
 \lambda_O=(\bar s/d_\pi)^2,
\]

\[
 d_{\rm all}=\min\{B_{\rm all},8(x+y+\bar t+\rho_n)\},\quad
 \lambda_R=(\bar t/d_{\rm all})^2.
\]

They are strictly positive even when all four budgets are zero, because
`h_n>0` for every `n>=1`.

For O, define the D1 treatment-vector event
`Z_T={T_1=...=T_n=0}`. On `Z_T`, set

\[
 \widehat a=0,\qquad \widehat\beta_O^{\rm raw}=0.
\]

On its complement, use the Candidate's first-max-coordinate rational chart,
exact normalization, and first `tau_n`-minimizer to define `hat a`, followed
by

\[
 \widehat\beta_O^{\rm raw}=P_1\{(Y-\widehat\mu)\widehat a\}.
\]

The R raw ratio is globally defined by its denominator floor. Define

\[
 \widehat\beta_O=\Pi_{[-3,3]}(\widehat\beta_O^{\rm raw}),\qquad
 \widehat\beta_R=\Pi_{[-3,3]}(\widehat\beta_R^{\rm raw}).
\]

Finally put

\[
 I_O=\mathbf1\{x\le y,\ \bar s\le\vartheta_\rho\},\qquad
 I_R=\mathbf1\{y<x,\ \bar t\le\vartheta_\rho\},
\]

\[
 \widehat\beta_\Gamma=I_O\widehat\beta_O+I_R\widehat\beta_R.
 \tag{S.1}
\]

The indicators cannot both be one; when both are zero (S.1) is exactly the
zero fallback. Branchwise clipping is equivalent to clipping after selection
because at most one branch is active and zero is already in the target
interval.

## Zero-treatment-vector probability and risk

The law assumptions give

\[
 E T^2=E\pi_0^2+v\ge v_-.
\]

Since `|T|<=B_0`,

\[
 \Pr(T\ne0)\ge\frac{E T^2}{B_0^2}\ge p_\rho,
 \qquad p_\rho:=v_-/B_0^2.
\]

Independence across D1 therefore yields

\[
 \Pr(Z_T)=\Pr(T=0)^n\le(1-p_\rho)^n\le e^{-p_\rho n}.
 \tag{S.2}
\]

The clipped zero loss is at most three. Maximizing
`sqrt(n)e^{-p_rho n}` over positive real `n` gives

\[
 3\Pr(Z_T)\le \frac3{\sqrt{2e p_\rho}}n^{-1/2}.
 \tag{S.3}
\]

Thus the piecewise definition adds only a fixed-`rho` contribution to the O
expectation constant.

## Borel definedness

- `Z_T` is a finite intersection of coordinate preimages of `{0}`.
- On its complement, the first largest-magnitude coordinate with deterministic
  tie breaking is Borel; the rational chart and first-within-tolerance rule are
  Borel under M1.
- Initial fits and the R rational minimizer are Borel by the countable
  representations and coercive finite-dimensional objectives.
- Raw outputs use finite arithmetic and positive/floored denominators.
- Projection, deterministic indicators, multiplication, and addition preserve
  Borel measurability.

Therefore (S.1) is one Borel sample function, not an estimator schema.

## Unsafe-cell fallback

Let `delta_rho=vartheta_rho/C_rad>0` and
`q=n^{-1/2}`. For all `n>=1`,

\[
 h_n^2=\frac{\log(en)}n\le\frac2{\sqrt n}=2q,
\]

because `1+log n<=2sqrt(n)` with equality safely covered at neither endpoint.
If `h_n>delta_rho`, then `delta_rho^2<2q` and the zero loss at most three is
bounded by `12 delta_rho^{-2}q`.

Suppose `h_n<=delta_rho` and the O-oriented cell is unsafe. Then

\[
 C_{\rm rad}(s\vee h_n)>\vartheta_\rho
 \quad\Longrightarrow\quad s>\delta_\rho.
\]

If `t>=s/2`, then `M>=s^2/4`; otherwise `x<=y` implies
`b>a+s-t>s/2`, hence `P=s(b wedge s)>s^2/2`. Thus
`X>delta_rho^2/4`.

On the R-oriented unsafe cell the mirror argument gives `t>delta_rho`;
either `M>=t^2/4`, or `y<x` and `s<t/2` imply `a>t/2` and
`O>t^2/2`. Consequently, on every unsafe cell,

\[
 |0-\beta(P)|\le 12\delta_\rho^{-2}(q+X). \tag{S.4}
\]

The strict unsafe complement and weak safe predicate handle
`bar s=vartheta_rho` and `bar t=vartheta_rho` without a gap. The orientation
tie `x=y` belongs only to O.

## Q1 quantifier order

All tuning and indicators use only fixed `rho`, `n`, the declared budgets,
and the represented public pair. They use no law, nuisance truth, population
comparator, realized error, denominator event, or branch risk. For each fixed
`Gamma`, (S.1) is selected before the inner law supremum. Comparator functions
may be chosen after fixing `P` only as proof witnesses; they do not enter the
rule.

Once the fixed-pair uniform risk inequality is established, it supplies a
legal competitor inside `inf_{delta_Gamma Borel}`. Only then is the outer
`sup_Gamma` taken. No common cross-pair estimator and no supremum/infimum
exchange is used.

## Boundary verdict

The definition covers `n=1`, all-zero budgets, orientation ties, safe
equalities, cap equalities, and unsafe cells. It changes no model assumption
or learner information.

