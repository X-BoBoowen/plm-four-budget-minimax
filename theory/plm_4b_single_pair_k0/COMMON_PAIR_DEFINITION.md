# Common-pair definition

Status: exact symbolic construction for the frozen Level-2 target.

Fix `rho,n,a,s,b,t` as in the protocol. Put `N=2n`, `q=n^{-1/2}`, `v0=v_-`, and retain Candidate-C5's positive constants

`m_rho=min{1/64,v0/(4B0),(B0-sqrt(v0))/4}`,

`lambda_rho=min{1,192 c_rad/23,128 B_G}`,

and `L=sqrt(v0)+2m_rho`.

## Active large branches

Define indicators before any hard choice:

- P active iff `n>=16`, `s^2>=q`, and `s(b∧s)>0`;
- O active iff `n>=16`, `t^2>=q`, and `t(a∧t)>0`;
- ab active iff `n>=16`, `a^2+b^2>=q`, and `ab>0`;
- M active iff `n>=16`, `(s∧t)^2>=q`, and `s∧t>0`.

For an active component retain its original dictionary size:

- `p_P=ceil(exp(64Ns^2))`;
- `p_O=ceil(exp(64Nt^2))`;
- `p_ab=ceil(exp(64N(a^2+b^2)))`;
- `p_M=ceil(exp(64N(s∧t)^2))`.

Inactive counts are zero. Put `K=p_P+p_O+p_ab+p_M` and

`m*=max{1,ceil(log_2(K+1))}`.

Then `(Z/2Z)^{m*}` has at least `K` distinct nonzero characters. Allocate four disjoint public frequency sets `J_P,J_O,J_ab,J_M` of the displayed sizes. Embed this one finite group into the already fixed infinite standard Borel ambient space using the frozen measurable injection, extend characters by zero off the block, and let `P_X*` be uniform on the entire block.

## Amplitudes

For active P, with `w_P=b∧s`, use

`eta_P=m_rho w_P/4`, `gamma_P=lambda_rho s/256`,

`Delta_P=2 eta_P gamma_P/v0`, `kappa_P=gamma_P+Delta_P eta_P`.

For active O, with `w_O=a∧t`, use

`gamma_O=lambda_rho m_rho t/4`, `eta_O=w_O/256`,

`Delta_O=gamma_O eta_O/(v0+gamma_O^2)`.

For active M, with `w_M=s∧t`, use

`gamma_M=lambda_rho m_rho w_M/4`, `eta_M=lambda_rho w_M/256`,

`Delta_M=gamma_M eta_M/(v0+gamma_M^2)`.

The active ab amplitudes remain Candidate-C5's

`eta_ab=m_rho b/4`, `gamma_ab=a/512`,

`Delta_ab=2eta_ab gamma_ab/v0`, `kappa_ab=gamma_ab+Delta_ab eta_ab`.

## One public pair

Before component, coordinate, sign, label, or data, publish

`G_mu*={0}`

union `{sigma gamma_P phi_j, sigma kappa_P phi_j: j in J_P, sigma in {+1,-1}}`

union `{sigma eta_M phi_j: j in J_M, sigma in {+1,-1}}`,

and

`G_pi*={0}`

union `{sigma gamma_O phi_j: j in J_O, sigma in {+1,-1}}`

union `{sigma gamma_M phi_j: j in J_M, sigma in {+1,-1}}`.

Terms belonging to inactive branches are omitted. `J_ab` never enters a public class: it indexes off-class truths only. The classes are finite unions, not linear spans and not additive products.

Set `Gamma*=(G_mu*,G_pi*)`. This is the unique public pair used for all subfamilies at the fixed cell.
