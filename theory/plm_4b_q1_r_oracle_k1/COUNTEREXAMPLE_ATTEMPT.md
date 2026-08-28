# Unique Falsifier: Confidence-Dependent Edit Amplification

The only registered falsifier attacks

`lambda_R=K_lambda(r/d)^2 ->0`,

especially the integrated terms `bd/(r sqrt n)` and `d/(nr)` when
`r=bar t` is at its stochastic floor or the cap in `d` is active.

## Exact rational budget grid

A finite grid used `n=m^2` with dyadic integer `m`, rational proxy
`h=q=1/m`, dyadic `b,t,x`, `y=b+t<x`, `r=max(t,q)`, and
`d=min{1,x+y+r}`.  All arithmetic was performed with exact fractions.  Over
11,022 legal tuples, the largest normalized dangerous ratio

`[bd/(r sqrt n)+d/(nr)]/[q+bx+y^2]`

was `8/7`, at `m=4,x=1/2,b=1/4,t=0`.  The cap was active there.  This is a
search diagnostic only, not a proof.

## Analytic exclusion

The exact frozen quantities satisfy both

`d<=B_all`, `d<=K_d(x+y+r+rho_n)`, and `r sqrt n>=C_rad`.

Consequently

`bd/(r sqrt n)
 <=C{bx+by+b/sqrt n+b rho_n/(r sqrt n)}
 <=C{bx+y^2+q}`,

and

`d/(nr)<=B_all/(n C_rad h_n)<=Cq`.

These inequalities are uniform as `lambda_R->0`; the apparent explosion in
the edit norm always carries either a confidence factor or the fixed
approximation `b`, and the stochastic floor in `r` supplies the missing
denominator.  The tolerance factor obeys `ell<=Cq`.

The same argument covers `t=0`, `b<<t`, `b=0`, `y/x->0`, `x<h_n`, and an
active cap.  The denominator rare event has probability `K exp(-c n)` and a
clipped loss, so it cannot create a larger expected rate.  A confidence-level
grid non-hit is not used in this conclusion.

Verdict: `NO LEGAL Q1/M1 COUNTEREXAMPLE; THE UNIQUE AMPLIFICATION ROUTE IS
ANALYTICALLY EXCLUDED`.
