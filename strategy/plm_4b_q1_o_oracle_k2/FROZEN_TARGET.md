# Frozen O Target

Freeze time: `2026-08-23T16:28:23.0110761+08:00`.

Status: `FROZEN / TO BE CERTIFIED OR REFUTED`.

Let

\[
q=n^{-1/2},\qquad x=a+s,\qquad y=b+t,
\qquad T_\mu=ay+x^2.
\]

The target is

\[
\sup_{\Gamma\in\mathfrak C_{\mathrm{M1}}^{O\text{-safe}}}
\sup_{P\in\mathcal P(\Gamma)}
\mathbb E_P|\widehat\beta_{O,\Gamma}-\beta(P)|
\le C\{q+T_\mu\},
\]

where the O-safe public cell includes `x<=y`, `bar_s<=eta`, all frozen R3
safety/fallback rules, and the exact M1 interface.  The constant `C` may
depend only on `(B0,v_-,v_+,c_rad)` through the frozen symbolic DAG.

The quantifiers include `n=1`, zero budgets, cap-active and cap-inactive
`d_pi`, ties `x=y`, and the boundary `bar_s=eta`.  The target grants no
unknown nuisance, oracle denominator, near-best approximant, or realized
error to the learner.

