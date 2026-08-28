# Restricted O-Branch Oracle-Proof Attempt

Status: `DETAILED REDUCTION; INDEPENDENT NUMERICAL PROOF NOT CLOSED`.

## Eligible setting

Assume `x<=y`, `bar_s<=eta`, and the frozen initial-fit event

\[
\|\widehat\pi-\pi_0\|_2\le d_\pi,
\qquad
\|\widehat\mu-\mu_0\|_2+|\widehat\beta_0-\beta_0|
\le C(x+h_n).
\tag{O1}
\]

All conditioning below is on `D2`. The O weights use only `(X_i,T_i)` from
`D1`, so they are independent of the inference outcomes conditional on these
variables.

## Oracle comparator and finite objective

Let `u_i=T_i-pi0(X_i)`, `v=E[u^2]`,

\[
D_n=P_{n,1}(Tu),\qquad \bar a_i=u_i/D_n
\]

when `D_n` is nonzero. Bounded Bernstein concentration gives
`|D_n-v|<=v/2` outside an exponentially small event, since `v>=1/3` in the
Appendix experiment.

For

\[
H_\mu(a)=\sup_{\gamma\in\mathbb R,f\in\partial G_\mu}
\Phi_\mu(f,\gamma,a),
\]

the scalar supremum is finite exactly when `P_n(Ta)=1`. The oracle comparator
satisfies this equality. The HCS multiplier and norm-comparison inequalities
give, uniformly in `f`,

\[
|P_n(fu)|\le C\{\bar s\|f\|_2+\bar s^2\},
\qquad
|\|f\|_2-\|f\|_n|\le C\bar s,
\]

and hence Young's inequality yields

\[
H_\mu(\bar a)\le C\bar s^2.
\tag{O2}
\]

Thus the O objective has a finite comparator on this event. Its quadratic
part is coercive on the normalization hyperplane, while `H_mu` is finite and
lower semicontinuous there. This supplies a finite minimum under the frozen
optimization convention.

## Approximate objective comparison

Let `tilde_a` be the frozen DML initialization. Denominator concentration,
the truncation at `(2c)^-1`, and (O1) imply qualitatively

\[
\|\widetilde a-\bar a\|_n
\le C\{d_\pi+\sqrt{z/n}\}.
\tag{O3}
\]

The `tau_n`-approximate inequality gives

\[
\lambda_O\|\widehat a-\widetilde a\|_n^2+H_\mu(\widehat a)
\le
\lambda_O\|\bar a-\widetilde a\|_n^2+H_\mu(\bar a)+\tau_n.
\tag{O4}
\]

Since `H_mu>=0`, (O2)--(O4) and
`lambda_O=(bar_s/d_pi)^2` yield

\[
\|\widehat a-w\|_n
\le C\{d_\pi+\sqrt{z/n}+\sqrt{\tau_n/\lambda_O}\},
\tag{O5}
\]

where `w_i=u_i/v`, and

\[
H_\mu(\widehat a)
\le C\{\bar s^2+\lambda_O z/n+\tau_n\}.
\tag{O6}
\]

The frozen radii imply `lambda_O>=bar_s^2/36`; therefore
`sqrt(tau_n/lambda_O)<=6n^-4/bar_s=O(n^-7/2)`. Finiteness of (O4) also forces
the exact normalization `P_n(T hat_a)=1`.

## Error decomposition

For a fixed near-best `g_mu in G_mu`, normalization gives

\[
\widehat\beta_O-\beta_0
=P_n(\epsilon\widehat a)
+P_n((\mu_0-g_\mu)\widehat a)
+P_n((g_\mu-\widehat\mu)\widehat a).
\tag{O7}
\]

The last term is bounded by the adversarial constraint:

\[
|P_n((g_\mu-\widehat\mu)\widehat a)|
\le\|g_\mu-\widehat\mu\|_n^2+H_\mu(\widehat a).
\tag{O8}
\]

For the first two terms, add and subtract `w`. Conditional Hoeffding for the
bounded independent noises uses the squared coefficient sum, not a hidden
supremum norm, and gives

\[
|P_n\epsilon(\widehat a-w)|
\le C\|\widehat a-w\|_n\sqrt{z/n}.
\tag{O9}
\]

The approximation term satisfies

\[
|P_n(\mu_0-g_\mu)(\widehat a-w)|
\le C(a+\sqrt{z/n})\|\widehat a-w\|_n,
\tag{O10}
\]

while `P_n epsilon w` is the influence average and
`P_n(\mu0-g_mu)w` has expected absolute size `O(q)` by conditional centering.
Combining (O5)--(O10) yields the qualitative high-probability bound

\[
|\widehat\beta_O-\beta_0-\widehat\phi_{PLM}|
\le C\{a d_\pi+x^2+\bar s^2
+(a+d_\pi)\sqrt{z/n}+z/n\}.
\tag{O11}
\]

The frozen budget algebra reduces its right side to `C(T_mu+q+tail_z)`.

## First unresolved publication-grade implication

The argument above identifies every required identity, but it does not
certify that the *frozen numerical radius* `d_pi=min{6,64(y+bar_s+n^-4)}`
contains the initial-fit error with the exact constant 64 simultaneously with
the constants required in (O2)--(O3). The public source suppresses these as
`poly(c)` and does not prove generic Theorem 3.1. The present audit derives
the qualitative constant but has not expanded all symmetrization,
contraction, Bernstein, and denominator constants to validate the frozen
number 64.

Changing 64 after observing this gap is prohibited. Consequently (O11) is a
complete conditional reduction but not a closed independent proof for the
exact frozen estimator.

## Disposition

`O LAYER S PASSES; O LAYER I REMAINS UNFINISHED AT EXPLICIT UNIFORM CONSTANT CLOSURE`.

