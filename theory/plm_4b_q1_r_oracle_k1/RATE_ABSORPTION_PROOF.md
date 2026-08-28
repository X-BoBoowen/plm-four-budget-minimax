# R Rate-Absorption Proof

Write `q=n^-1/2`, `r=bar t`, `d=d_all`, and `rho=n^-6`.  Constants below are
fixed functions of the frozen regularity tuple.

## Elementary inequalities

For every `n>=1`, `log(en)<=2sqrt(n)`, so

`h_n^2=log(en)/n<=2q`.                                               (A1)

The frozen definitions imply

`r=C_rad(t vee h_n)>=C_rad h_n`,                                    (A2)

`d<=B_all`, and, including an active cap,

`d<=K_d(x+y+r+rho)`.                                                 (A3)

Also

`lambda_R d^2=K_lambda r^2`,                                        (A4)

and

`ell=sqrt(tau_n/lambda_R)
 =n^-6 d/(sqrt(K_lambda)r)
 <=C n^(-11/2)/sqrt(log(en))<=Cq`.                                  (A5)

## Deterministic terms

First, `r^2<=C(t^2+h_n^2)<=C(y^2+q)`.  By (A3),

`bd<=K_d{bx+by+br+b rho}`.                                          (A6)

Here `by<=y^2`.  If `r=C_rad t`, then `br<=Cbt<=Cy^2`.  If
`r=C_rad h_n`, then either `h_n<=x`, giving `br<=Cbx`, or
`x<h_n`, in which case `b<=y<x<h_n` and `br<=C h_n^2<=Cq`.
Finally `b rho<=Cq`.  Thus

`bd<=C(bx+y^2+q)`.                                                   (A7)

Equations (A1), (A4), (A5), `tau_n<=q`, and bounded `b+r` show

`R0<=C(q+bx+y^2)`.                                                   (A8)

## Integrated confidence terms

The following table integrates the exact `Rz` from the tail theorem.  The
tail variable has density dominated by a fixed multiple of `e^-z`; hence
`int_0^infinity z^{p/2}e^-z dz=Gamma(1+p/2)`.

| Tail term | Integral | Budget inequality | Destination |
|---|---:|---|---|
| `(1+b+d+y+r)sqrt(z/n)` | `C(1+b+d+y+r)q` | all coefficients are envelope bounded | `q` |
| `(bd/r)sqrt(z/n)` | `Cbd/(r sqrt n)` | (A9) below | `bx+y^2+q` |
| `z/n` | `C/n` | `q^2<=q` | `q` |
| `(d/r)z/n` | `Cd/(nr)` | (A10) below | `q` |
| `(z/n)^{3/2}` | `C n^-3/2` | `q^3<=q` | `q` |
| `ell sqrt(z/n)` | `Cell q` | (A5) | `q` |

For the dangerous comparator coefficient, (A2)--(A3) give

`bd/(r sqrt n)
 <=K_d[bx+by+br+b rho]/(r sqrt n)`

`<=C[bx+y^2+bq+rho]
 <=C(bx+y^2+q)`.                                                     (A9)

Indeed `r sqrt n>=C_rad sqrt(log(en))>=C_rad`, so the `bx` and `by`
terms only decrease; the `br` term is exactly `b/sqrt n`; and the `b rho`
term is at most `rho`.

For the quadratic amplification,

`d/(nr)<=B_all/(n C_rad h_n)
 =B_all/[C_rad sqrt(n log(en))]<=Cq`.                                (A10)

Thus no `log n/sqrt n` leakage occurs.  The logarithm is favorable in (A10),
while the only positive logarithm `h_n^2` was already bounded by `2q`.

Combining (A8)--(A10) proves that the deterministic tail offset and every
integrated confidence term are bounded by `C(q+bx+y^2)`.

## Twelve boundary regimes

1. `h_n<=x`: the `b h_n` term goes to `bx`.
2. `x<h_n`: R safety gives `b<=y<x<h_n`, so `b h_n<=h_n^2<=2q`.
3. `t=0`: `r=C_rad h_n>0`; (A9)--(A10) remain finite.
4. `b=0`: Z03 and the approximation part of D01 vanish after comparator
   slack tends to zero.
5. `y<<x`: (A9) uses `bx` and never divides by `y`.
6. `y upward x`: only `y<x` is used; no margin `x-y` occurs.
7. `r` t-dominated: `br<=Cy^2` and `r^2<=Cy^2`.
8. `r` h-dominated: use the two `h_n<=x`/`x<h_n` subcases and (A1).
9. cap inactive: `d=K_d(x+y+r+rho)` and all displays are direct.
10. cap active: both (A2) and the minimum upper bounds (A3) remain true;
    there is no cap-generated constant remainder.
11. `bar t=eta`: positivity and all frozen inequalities are non-strict, so
    the safe-boundary equality passes unchanged.
12. `n=1`: `q=1`, and clipped absolute loss `<=6<=6q` closes the case
    without a false empirical-denominator assertion.
