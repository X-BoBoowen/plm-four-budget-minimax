# R Learner Full-Proof Audit

Let `e_pi=hat pi-pi0` and `m0=beta pi0+mu0`.  Conditional on D2,

`E[(T-hat pi)^2|D2]=v+||e_pi||2^2>=v_-`.

Bounded Bernstein therefore proves a `v_-/2` denominator event on the
registered tail range; the estimator's truncation and final clipping define
the complement.  This proves U18 without termwise cancellation.

Direct substitution in the R numerator gives the following exhaustive
inventory: the efficient average `P_1 epsilon u`; denominator perturbation;
`P_1(m0-hat m)u`; centered `u e_pi`; the `e_pi^2` contribution; the fixed
propensity approximation term; and the calibrated
`(m0-hat m)(g_pi-hat pi)` term.  This algebra proves U19 but not bounds on
the terms.

The first unclosed implication is the two-sample comparison

`H_pi(m0(X_1:n)) small + approximate objective inequality => one uniform calibration bound valid at hat pi-g_pi`,

where `hat m` depends on D2 and X1:n, the reference outcome moment is from
D2, and the target treatment moment is from D1.  The old proof uses a generic
multiplier sentence rather than an explicit nested conditional event.  Thus
U15--U17 and the assembled U20 tail remain `UNRESOLVED`; no first-order term
is declared absent without that event.

