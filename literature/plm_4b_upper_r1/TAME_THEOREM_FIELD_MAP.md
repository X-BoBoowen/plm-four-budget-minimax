# TAME Theorem Field Map

## Native interfaces

| Field | Appendix A.1 | TAME v1 | R1 use |
|---|---|---|---|
| sample | `2n` i.i.d. tuples | split `D1,D2`, `n` each | exact match |
| target/loss | PLM coefficient; expected absolute loss | PLM coefficient; high-probability deviation from influence average | requires tail lift |
| classes | arbitrary public `F` with existence of bounded witness `G` | supplied bounded reference `G0` | witness must be selected and executable |
| stochastic budget | `sup_{r>=s} R_n(r;dG)/(3r)<=s` | HCS critical radius strictly above `sqrt(log n/n)` | threshold bridge required |
| initial fits | potential black-box models; Appendix theorem does not spell out selectors | exact argmins in (3.4) | approximate measurable ERM required |
| tuning | budgets known | `lambda asy (delta_stoc/delta)^2` | fixed constant interpretation required |
| branch | Appendix says combine SADE and DML | TAME-2 compares total upper errors | R1 must preselect by budgets |
| range | budgets in `[0,1]^4` | Theorem 3.1 needs small reference stochastic radius and `t<=n/C` | finite partition required |

## Exact Theorem 3.1 fields

### Shared

- Condition 2.1: bounded coefficient/nuisances/noises and
  `E[u^2]>=1/c`.
- Condition 3.1: `G0 in HCS(delta_stoc;n,nu_x)`; all three initial
  estimates bounded and independent of `D1`.
- `delta_stoc<=1/Ctilde`.
- confidence `z in [1,n/Ctilde]`.
- probability at least
  `1-[2 exp(-z)+exp(-n delta_stoc^2)]`.

### O

- membership: `hat_mu in G0`;
- opposite initial error: `||hat_pi-pi0||_2<=delta_pi`;
- tuning: `lambda asy (delta_stoc/delta_pi)^2`;
- bound (before the common constant):

  `inf_g [ ||g-mu0|| delta_pi + ||g-hat_mu||^2 + delta_stoc^2
  + sqrt(z/n){delta_pi+||g-mu0||+(1+lambda)sqrt(z/n)} ]`.

### R

- membership: `hat_pi in G0`;
- all-initial error:
  `||hat_mu-mu0||+||hat_pi-pi0||+|hat_beta-beta0|<=delta_all`;
- tuning: `lambda asy (delta_stoc/delta_all)^2`;
- bound:

  `inf_g [ ||g-pi0|| delta_all + ||g-hat_pi||^2
  + (delta_stoc+||hat_pi-pi0||)^2
  + sqrt(z/n){delta_all+||g-pi0||+(1+lambda)sqrt(z/n)} ]`.

## TAME-2 specialization

Condition 3.2 assumes two HCS classes and defines separate approximation
budgets. Equation (3.4) uses exact least-squares argmins. Equation (3.6) uses
O with `G_mu` and `lambda=(s/delta_pi)^2` when the outcome total is no
larger, and R with `G_pi` and `lambda=(t/delta_mu)^2` otherwise.

Corollary 3.2 assumes `delta_mu+delta_pi=o(1)` and gives the geometric-minimum
formula only with an `o(n^-1/2)` remainder and high probability. It is not the
global finite-sample result required by R1.

## Decisive source gaps

1. The public v1 package does not contain the promised proof of Theorem 3.1
   with explicit `lambda` dependence.
2. `asymp` does not identify a numerical admissible interval for `lambda`.
3. Exact argmin attainment and measurable selection are not addressed for
   arbitrary nonclosed/nonconvex classes.
4. Theorem A.1 states a global minimax upper, but its Appendix page does not
   define the promised budget-based combination in sufficient estimator-level
   detail to validate the frozen R1 branch.

These gaps do not by themselves refute the source theorem statements. They do
prevent treating the prior K2 reduction as already publication-grade.

