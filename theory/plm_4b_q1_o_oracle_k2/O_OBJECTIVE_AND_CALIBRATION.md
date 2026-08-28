# O Objective Comparison and Calibration

Status: `PROVED UNDER FROZEN M1`.

For `1<=z<=c_On`, put

\[
r=\bar s,\quad d=d_\pi,\quad w_z=\sqrt{z/n},\quad
\delta_z=r+w_z,\quad \ell=\sqrt{\tau_n/\lambda_O}.
\]

The Borel selector is exactly normalized and satisfies

\[
F_O(\widehat a)\le F_O(a_0)+\tau_n.
\tag{1}
\]

Since `H_mu>=0`, the comparator and initialization certificates give

\[
\|\widehat a-\widetilde a\|_n
\le C\left\{d+w_z+{r+w_z\over\sqrt{\lambda_O}}+\ell\right\},
\tag{2}
\]

\[
\|\widehat a-a_0\|_n
\le C\left\{d+w_z+{r+w_z\over\sqrt{\lambda_O}}+\ell\right\},
\tag{3}
\]

and

\[
H_\mu(\widehat a)
\le C\{(r+w_z)^2+\lambda_O(d+w_z)^2+\tau_n\}.
\tag{4}
\]

No confidence term from `delta_z/sqrt(lambda_O)` is suppressed.  Using

\[
\sqrt{\lambda_O}=\sqrt{K_\lambda},{r\over d},
\]

and adding the oracle-denominator edit from (6) of
`ORACLE_COMPARATOR_PROOF.md` yields the line-complete weight bound

\[
M_z:=\left\|\widehat a-{u\over v}\right\|_n
\le C\left\{d+w_z+w_z^2+{d\over r}w_z+\ell\right\}.
\tag{5}
\]

Here the base term `r/sqrt(lambda_O)=d/sqrt(K_lambda)` is included in `d`.
Also `lambda_O d^2=K_lambda r^2`, and (5) of the initial-fit certificate
implies `lambda_O d w_z<=C r w_z`.  Thus (4) may be recorded as

\[
H_\mu(\widehat a)
\le C\{r^2+r w_z+w_z^2+\tau_n\}.
\tag{6}
\]

## Calibration

For every represented `f in Delta G_mu`, exact normalization cancels the
scalar direction:

\[
\sup_{\gamma\in\mathbb R}\Phi_\mu(f,\gamma,\widehat a)
=|P_1(f\widehat a)|-P_1f^2.
\]

Therefore

\[
|P_1(f\widehat a)|\le P_1f^2+H_\mu(\widehat a).
\tag{7}
\]

The K0 uniform process event and the D2 joint-fit event are constructed
before substituting a fitted index.  Choose a represented near-best
`g_mu` with `||g_mu-mu_0||_2<=a+epsilon`; then
`f=g_mu-hat mu` is represented and legal in (7).  The all-`z` joint-fit and
fixed-function norm inequalities give

\[
\|g_\mu-\widehat\mu\|_n
\le C(x+r+w_z+\rho_n).
\tag{8}
\]

Combining (6)-(8), and then letting `epsilon` decrease to zero, gives

\[
|P_1\{(g_\mu-\widehat\mu)\widehat a\}|
\le C\{x^2+r^2+(x+r)w_z+w_z^2+\tau_n\}.
\tag{9}
\]

The `tau_n` term is objective-value slack; `ell` is the corresponding
weight-distance slack and remains separately visible in (5).  Zero
approximation budgets are handled by a deterministic near-best sequence;
attainment is never assumed.

