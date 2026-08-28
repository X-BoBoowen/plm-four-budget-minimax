# Exact R Error Identity

On D1 define

`e_pi=hat pi-pi0`, `r_m=hat m-m0`, `u=T-pi0(X)`,

`D=P1(T-hat pi)^2=P1(u-e_pi)^2`.

On the event `D>=v_-/2`, the frozen floor is inactive.  Since

`Y=m0+beta0 u+epsilon`, `T-hat pi=u-e_pi`,

the raw numerator is

`P1[(Y-hat m)(T-hat pi)]
 =P1[(beta0 u+epsilon-r_m)(u-e_pi)]`.

Subtract

`beta0 D=beta0 P1[u^2-2u e_pi+e_pi^2]`.

The `beta0 P1u^2` terms cancel, while
`-beta0 P1u e_pi-(-2beta0 P1u e_pi)=beta0 P1u e_pi`.
Therefore

`D(hat beta_R^raw-beta0)
 =P1[epsilon(u-e_pi)]-P1[r_m(u-e_pi)]
  +beta0{P1[u e_pi]-P1[e_pi^2]}`.                                  (EI)

The signs in (EI) are consequently `+epsilon u`, `-epsilon e_pi`,
`-r_m u`, `+r_m e_pi`, `+beta0 u e_pi`, and `-beta0 e_pi^2`.

For influence comparison, write `I=P1(epsilon u)` and

`D^{-1}I=v^{-1}I+(D^{-1}-v^{-1})I`.                                 (IP)

The second term in (IP) is the denominator-perturbation remainder; it is not
part of (EI) a second time.  If `D<v_-/2`, the frozen denominator uses
`v_-/2` and the final scalar is clipped.  Thus (EI) is invoked only on the
certified inactive-truncation event, and clipping controls its complement.

The six algebraic terms in (EI), the single perturbation term in (IP), the
fixed propensity comparator, optimization tolerance, and clipped failure
contribution are each assigned once in `NUMERATOR_TERM_LEDGER.md`.
