# Frozen R-Branch Expected-L1 Target

Freeze time: `2026-08-23T16:01:10.4221545+08:00`.

For `q=n^-1/2`, `x=a+s`, `y=b+t`, and

`T_pi=bx+y^2`,

the target is

`sup_{Gamma in C_M1^{R-safe}} sup_{P in P(Gamma)}
 E_P|hat beta_{R,Gamma}-beta(P)| <= C{q+T_pi}`.

The R-safe class uses every frozen R3 condition, including `y<x` and
`bar t<=eta`.  The estimator is exactly the one in `FROZEN_R_ESTIMATOR.md`.
The constant `C` may depend only on `(B0,v_-,v_+,c_rad)` through the frozen
R3 DAG; it may not depend on `Gamma,P,n,a,s,b,t`.

Required proof interfaces are: all-`z` U01/U02, re-audited U18/U19, complete
U20, an actual event family and integration for U21, and clipped failure
control.  K0 supplies only the simultaneous calibration core.  This target
does not imply an O bound, global selected upper, lower bound or full
characterization.
