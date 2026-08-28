# O-Branch All-z Tail Theorem

Status: `PROVED UNDER FROZEN Q1/M1`.

There are constants `c_O>0`, `C_O<infinity`, and `K_O<infinity`, depending
only on the frozen regularity tuple, such that for every legal O-safe pair,
every legal law, and every `1<=z<=c_On`,

\[
P\left(
|\widehat\beta_O-\beta_0|>
C_O\{\mathcal R_0^O+\mathcal R_z^O\}
\right)\le K_Oe^{-z}.
\tag{1}
\]

With

\[
r=\bar s,\quad d=d_\pi,\quad w_z=\sqrt{z/n},\quad
\ell=\sqrt{\tau_n/\lambda_O},
\]

the unsimplified rates are

\[
\boxed{
\mathcal R_0^O
=ad+x^2+r^2+\lambda_Od^2+\tau_n+\ell(a+r)
}
\tag{2}
\]

and

\[
\boxed{
\begin{aligned}
\mathcal R_z^O
=&\;(1+a+d+x+r)w_z
+{ad\over r}w_z\\
&+\left(1+{d\over r}\right)w_z^2
+w_z^3+\ell w_z.
\end{aligned}}
\tag{3}
\]

In particular, (3) visibly retains

\[
d\sqrt{z/n},\quad {ad\over r}\sqrt{z/n},\quad
{d z\over nr},\quad z/n,\quad (z/n)^{3/2}.
\]

## Proof assembly

Intersect the following events at the same confidence level, with the frozen
finite allocation of `z`:

1. D2 all-`z` treatment and joint-fit multiplier/quadratic shells;
2. D1 empirical norms for the D2-selected fixed functions;
3. D1 treatment-residual multiplier/quadratic shells for `Delta G_mu`;
4. oracle-denominator Bernstein;
5. conditional D1 outcome-noise inequalities after weights are fixed.

The K0 shell sums and finite union bound give exceptional probability
`K_Oe^{-z}`.  On their intersection, the comparator, initialization,
objective, calibration, and exact identity theorems apply.  Substitution of
the five numerator bounds and literal expansion of `M_z` gives (2)-(3).

The fitted denominator floor itself never fails: it is always at least
`v_-/2`, and its active and inactive cases are both covered by the projection
inequality.  The phrase “denominator-floor failure” in the tail ledger means
failure of the oracle comparison event `D_O>=v_-/2`, already included in the
fourth event.  On that event `T_{1:n}` cannot be zero; hence normalization-
hyperplane failure is also absent.  Its unconditional probability has the
separate exponential certificate in the Borel theorem.

For `z>c_On`, final clipping bounds loss by `6`; this supplies the terminal
exponentially small remainder used in expectation integration.  No R-branch
identity or variable substitution is used in (1)-(3).

