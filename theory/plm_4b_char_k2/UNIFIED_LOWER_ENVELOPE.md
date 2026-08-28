# Unified Four-Budget Lower Envelope

## Theorem

There is a universal constant `c>0` such that for every integer `n>=1` and
every legal `(a,s,b,t) in [0,1]^4`,

\[
m(n,(a,s),(b,t))\ge c\left[
q+(a+s^2)(b+t^2)+(s\wedge t)^2
+t(a\wedge t)+s(b\wedge s)
\right].
\tag{1}
\]

## Combination proof

Let

\[
R_0=q+AB+M,\quad R_O=t(a\wedge t),\quad R_P=s(b\wedge s).
\]

The source theorem supplies `m>=c_0 R_0`. Theorem O supplies
`m>=c_O R_O`, and Theorem P supplies `m>=c_P R_P`. These three results may
and do use different public adversarial class pairs. This is legal because
each lower bound is a statement about the same scalar minimax number after
the outer supremum over class pairs.

With `c_min=min(c_0,c_O,c_P)`,

\[
m\ge c_{\min}\max\{R_0,R_O,R_P\}
\ge \frac{c_{\min}}3(R_0+R_O+R_P),
\]

which is (1). No Bayes risks, priors, or distributions from the three proofs
are added together.

## Boundary coverage

All five nonparametric summands are nonnegative. Thus setting any budget to
zero simply deletes the affected terms; no limiting convention or division by
a budget is used. The parametric lower remains at the all-zero corner.

## Verdict

`GATE 3 PASS — UNIFIED GLOBAL LOWER ENVELOPE PROVED`.

