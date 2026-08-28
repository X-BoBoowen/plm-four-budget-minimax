# Separate-Reference-Class O Calibration Lemma

Status: `PROVED UNDER FROZEN M1`.

Assume the O-safe cell and `E0`. Write `u=T-pi0(X)`,
`v=E u^2`, `D_n=P_{n,1}(Tu)`, and `a0_i=u_i/D_n`.

## Comparator and normalization

Frozen Bernstein bounds give `|D_n-v|<=v_/2`; hence `D_n>=v_/2` and

\[
P_{n,1}(Ta_0)=1.
\tag{1}
\]

For any `f` in the countable dense difference class,

\[
|P_{n,1}(fa_0)|-P_{n,1}f^2
\le \frac{2K_H}{v_-}
\{\bar s\|f\|_2+\bar s^2\}-P_{n,1}f^2.
\]

C02 and `2uv<=u^2/2+2v^2` show that the supremum is at most
`K_cmp bar_s^2`. Density extends the same value to the represented full
difference class. Thus

\[
H_\mu(a_0)\le K_{cmp}\bar s^2.
\tag{2}
\]

## Initial weight distance

Let `tilde_a=(T-hat_pi)/tilde_D_O`, with the frozen floor. Add and subtract
`u/v`, use (1), the treatment-fit bound, and the two denominator
concentration inequalities. The four resulting terms have coefficients at
most `16B0^2(1+v_-^{-2})(K_H+K_fit)`, which is below `K_cmp`. Hence

\[
\|\widetilde a-a_0\|_n
\le K_{cmp}\{d_\pi+\sqrt{z/n}\}
\tag{3}
\]

on the registered `D1` tail event at level `z`.

## Approximate objective comparison

The scalar supremum in `H_mu(a)` is finite exactly on
`P_n(Ta)=1`. Since (2) is finite, the M1 approximate minimizer has finite
objective and therefore satisfies the normalization exactly. Its defining
inequality and `H_mu>=0` give

\[
\|\widehat a-\widetilde a\|_n
\le K_{obj}\{d_\pi+\sqrt{z/n}
+\sqrt{\tau_n/\lambda_O}\}.
\tag{4}
\]

The same comparison gives

\[
H_\mu(\widehat a)
\le K_{obj}\{\bar s^2+\lambda_Od_\pi^2
+\lambda_Oz/n+\tau_n\}.
\tag{5}
\]

Because `lambda_O d_pi^2=K_lambda bar_s^2` and `lambda_O<=1/16`, every
coefficient in (4)--(5) is below the frozen `K_obj` or `K_cal` node.

## Orientation-specific calibration

For every required `f=g-hat_mu` in the represented difference class,
normalization removes the unbounded scalar direction and the definition of
`H_mu` gives the exact one-sided inequality

\[
|P_{n,1}(f\widehat a)|
\le P_{n,1}f^2+H_\mu(\widehat a).
\tag{6}
\]

Substituting (5) proves C11. This argument uses the outcome reference class
only; no same-class identification with `G_pi` and no TAME theorem is used.

## Constant verdict

C07, C09, C10 and C11 are downstream only of earlier DAG nodes. There is no
backward edge from `K_cal`, `K_lambda`, `K_d` or `eta` to a comparator or
empirical-process constant.

