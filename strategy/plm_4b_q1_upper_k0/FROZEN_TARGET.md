# Frozen Simultaneous Two-Sample Calibration Target

Freeze time: `2026-08-23T15:35:10.1598682+08:00`.

Fix any legal Q1/M1 pair `Gamma`, any `P in P(Gamma)`, and independent halves
`D1,D2` of size `n`.  Let `H=Delta G_pi`, with envelope `2B0`, and let the
M1 first-within-tolerance initial fits on D2 be
`(hat beta0,hat mu,hat pi)`.  Put

`m0=E[Y|X]=beta0 pi0+mu0`, `xi=Y-m0(X)`,

`tilde m_i=hat beta0 hat pi(X_i)+hat mu(X_i)` for D1 covariates, and

`H_pi(m)=sup_{f in H}{|P2(Yf)-P1(mf)|-P1(f^2)}`.

Let `hat m` be the M1 Borel `tau_n`-approximate minimizer of

`lambda_R ||m-tilde m||_{n,1}^2+H_pi(m)`.

Write `h_n=sqrt(log(en)/n)`, `bar t=C_rad(t vee h_n)`, and
`delta_z=bar t+sqrt(z/n)`.  The target asserts that constants
`c,K<infinity`, depending only on `(B0,v_-,v_+,c_rad)`, exist such that for
every `1<=z<=c n` an event `E_z` satisfies

`P(E_z^c)<=K exp(-z)`,

and simultaneously:

1. every D2 initial-fit multiplier/quadratic process required for U01/U02
   obeys its localized relative-plus-`delta_z^2` inequality;
2. for all `f in H`,
   `|P2(Yf)-P(m0 f)|<=K{delta_z||f||2+delta_z^2}`;
3. for all `f in H`,
   `|(P1-P)(m0 f)|+|(P1-P)f^2|
    <=K{delta_z||f||2+delta_z^2}`;
4. all D1 denominator multipliers/quadratics obtained after freezing D2 fits
   obey the same form, with their displayed fixed conditional multiplier;
5. `H_pi(m0(X_1:n))<=K delta_z^2`;
6. `||tilde m-m0||_{n,1}<=K(d_all+delta_z)`;
7. approximate objective comparison gives
   `H_pi(hat m)<=K{delta_z^2+lambda_R(d_all+delta_z)^2+tau_n}` and
   `||hat m-m0||_{n,1}<=K{d_all+delta_z+delta_z/sqrt(lambda_R)
   +sqrt(tau_n/lambda_R)}`;
8. for every represented `f in H`,
   `|P1((m0-hat m)f)|<=K{||f||2^2+delta_z^2
   +lambda_R(d_all+delta_z)^2+tau_n}`;
9. the preceding uniform inequality may be evaluated at
   `f=hat pi-g_pi` for every deterministic represented near-best `g_pi`,
   without conditioning on D1 treatments or outcomes;
10. at `z_*=max{1,n bar t^2}` (capped at the allowed range), items 5--9 imply
    U15--U17 with `bar t^2` in place of `delta_z^2`; for general `z`, every
    additional `delta_z/sqrt(lambda_R)` tail contribution is retained and
    must integrate without adding a deterministic rate term.

The assertion includes `s=0`, `t=0`, `b=0`, radii below `t`, `n=1`, and
`z` near `cn`, without division by a zero budget.  Constants are independent
of `Gamma,n,a,s,b,t,P`.

