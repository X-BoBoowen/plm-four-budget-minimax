# Initial Propensity Certificate

Status: `PROVED FOR EVERY 1<=z<=c_O n`.

Put `w_z=sqrt(z/n)`.  The M1 `tau_n`-approximate treatment least-squares
basic inequality, the K0 multiplier/quadratic shells, and
`sqrt(tau_n)=rho_n` give

\[
\|\widehat\pi-\pi_0\|_2
\le K_{fit}\{b+t+\bar t+w_z+\rho_n\}.
\tag{1}
\]

This is an all-confidence statement; the `w_z` term is not folded into a
base radius.

## Why `d_pi` dominates the base radius

On the O cell, `t<=y` and

\[
\bar t=C_{rad}(t\vee h_n)
\le C_{rad}y+C_{rad}h_n
\le C_{rad}y+\bar s.
\tag{2}
\]

Consequently

\[
y+\bar t+\rho_n
\le(1+C_{rad})y+\bar s+\rho_n.
\tag{3}
\]

If the cap in `d_pi` is inactive, the frozen inequality defining `K_d`
and (3) imply that the deterministic part of (1) is at most `d_pi`.  If the
cap is active, the trivial envelope bound
`||hat pi-pi0||_2<=B_pi=d_pi` applies.  In both cases,

\[
\|\widehat\pi-\pi_0\|_2\le C(d_\pi+w_z).
\tag{4}
\]

No identification of `bar t` with `bar s` is used.

The O safety rule also yields

\[
d_\pi\ge K_d\bar s,qquad
0<\lambda_O=K_\lambda(\bar s/d_\pi)^2\le1/16.
\tag{5}
\]

Indeed, both arguments of the minimum defining `d_pi` are at least
`K_d bar s`: the second trivially, and the cap because
`bar s<=eta<=B_pi/K_d`.

Conditional on D2, ordinary bounded square concentration on D1 gives the
empirical counterpart

\[
\|\widehat\pi-\pi_0\|_n\le C(d_\pi+w_z).
\tag{6}
\]

The common-event failure probability for (1) and (6) is at most
`K exp(-z)` after the frozen finite allocation.

