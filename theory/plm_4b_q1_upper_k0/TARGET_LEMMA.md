# Simultaneous Two-Sample Calibration Lemma

Status: `PROVED IN K0 UNDER THE FROZEN M1 MODEL`.

Use the notation of `strategy/plm_4b_q1_upper_k0/FROZEN_TARGET.md`.  There are
constants `c,K>0`, depending only on the frozen regularity tuple, such that for
every fixed legal Q1/M1 pair, every legal law, every `n>=1`, and every
`1<=z<=cn`, an event `E_z` has probability at least `1-Ke^{-z}` and satisfies
all ten frozen target clauses.

In particular, with `delta_z=bar t+sqrt(z/n)`, simultaneously for every
`f in Delta G_pi`,

`|P2(Yf)-P(m0f)|+|(P1-P)(m0f)|+|(P1-P)f^2|
 <=K{delta_z||f||2+delta_z^2}`,

`H_pi(m0(X_1:n))<=K delta_z^2`,

`H_pi(hat m)<=K{delta_z^2+lambda_R(d_all+delta_z)^2+tau_n}`,

and

`|P1((m0-hat m)f)|
 <=K{||f||2^2+delta_z^2+lambda_R(d_all+delta_z)^2+tau_n}`.

The last display holds at the random represented index
`f=hat pi-g_pi`.  No product-class complexity is assumed.  At
`z=n bar t^2`, safe-radius constant ordering gives `delta_z=2bar t`, so these
inequalities give the frozen U15--U17 forms.  For general `z`, the explicit
`delta_z/sqrt(lambda_R)` distance tail integrates to existing `q`, `bx` or
`y^2` contributions and adds no deterministic rate term.

This lemma does not assert the complete R oracle inequality or global upper
theorem.

