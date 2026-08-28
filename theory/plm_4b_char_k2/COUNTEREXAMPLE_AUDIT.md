# Counterexample and Falsifier Audit

| Attack | Result | Consequence |
|---|---|---|
| Replace `a wedge t` by `a` | when `a>>t`, the null kernel contains order `a^2`, exceeding the dictionary exponent `Nt^2` | truncation is necessary |
| Replace `b wedge s` by `b` | same divergence failure; additionally a binary propensity amplitude near one can violate `v>=1/3` | truncation and the P safety factor are necessary |
| Obtain P “by symmetry” | raw channels and residual variances differ | rejected; P was rebuilt |
| O alternative lacks zero outcome truth | `0` is explicitly included in `F_mu`, not assumed in `G_mu` by accident | passed |
| P alternative lacks zero propensity truth | `0` is explicitly included in `F_pi` | passed |
| P outcome class must contain zero | both labels use the same nonzero outcome truth; zero is not needed in `F_mu=G_mu` | passed |
| Difference-class complexity uses only one anchor | proof takes all pairwise differences and incurs the factor two | passed |
| Ceiling makes class too large | `log(2p)<=9nr^2` on the mixture branch | passed |
| Mixture search non-hit presented as proof | not used; analytic kernels and exact Gram identities are written | passed |
| Algebra fails at a zero face | inequalities force `V=X=0` when appropriate; all boundaries included | passed |
| Algebra only holds on a grid | six exhaustive analytic regimes prove global constants | passed |
| TAME consistency silently assumed | global upper uses Theorem 3.1, not the consistency-only corollary | passed after explicit reduction |
| High probability silently equated to expectation | tail integrated and estimate clipped | passed |
| Positive thickening changes the hard family | it changes only an unused declared upper budget | passed |

No exact counterexample to either orientation, the algebra theorem, or the
upper reduction survived the audit.

