# Hard-family membership and distance certificate

## Membership table

| Subfamily | Outcome truth | Propensity truth | Public membership/approximation | Gap |
|---|---|---|---|---|
| q | `0` | `0` | both zero in common classes | `2d_rho*/sqrt(n)` between labels |
| P | original `(gamma_P,kappa_P)` on `J_P` | `±eta_P` on `J_P` | outcome in class; propensity distance exactly `eta_P<=b` | `Delta_P=c_(P,rho) s(b∧s)` before testing constant |
| O | `eta_O`/zero on `J_O` | `gamma_O` on `J_O` | outcome distance `eta_O<=a`; propensity in class | `Delta_O>=c_(O,rho)t(a∧t)` |
| ab | original off-class amplitudes on `J_ab` | original off-class amplitudes on `J_ab` | exact distances bounded by `a,b` | `Delta_ab=m_rho ab/(1024v0)` |
| M | `eta_M`/zero on `J_M` | `gamma_M` on `J_M` | both in class | `Delta_M>=c_(M,rho)(s∧t)^2` |

## Raw-law preservation

For P/O/ab/M, conditional masses are exactly Candidate-C5 (C.13), (D.4), (E.4), and (F.3), with a character from the allocated band. A nonzero character on the larger common group is still Rademacher-valued. Therefore the existing positivity, normalization, conditional centering, exact residual variance `v0`, response centering, target range, and `B0` envelope calculations are unchanged atom by atom.

The common host changes neither the three-point treatment channel nor the binary response channel. It only supplies additional orthogonal characters that are absent from the selected raw law.

The q law is the three-point scalar construction in `COMMON_SUPPORT_CONSTRUCTION.md`. The cap `d_rho*=min{3,B0/16,B0/(16sqrt(v_-))}` makes its target and envelopes legal for all `n>=1`; its response probabilities lie strictly inside `[0,1]`.

## Common-reference and likelihood preservation

Within each nonparametric subfamily, averaging over `sigma=±1` produces the same label-independent reference law as in Candidate-C5. The algebraic identities

- P/ab: `Delta(v0+eta^2)=eta(kappa+gamma)`;
- O/M: `Delta(v0+gamma^2)=gamma eta`

are untouched. For two different coordinates in the same allocated band, the likelihood inner product contains `E_X phi_j phi_k=0`; equal/opposite signs give `1±K_l`. Consequently the exact finite Gram-mixture formula and all original chi-square/TV bounds survive verbatim.

For q, the label midpoint has the same X marginal and treatment law. Its likelihood coefficient is `h=2r d_rho* T/(sqrt(n)B0)`, giving exact energy `K_q=4(d_rho*)^2v0/(nB0^2)<=1/(64n)` and the original product-TV bound.

## Extra public functions do not alter laws

The functions in unused bands are deterministic entries in `Gamma*`; they are not evaluated and appended to the observation as extra random variables. Even if a learner evaluates them at observed X, this is a deterministic transformation of X and cannot add information beyond the observed data. The full arbitrary-estimator argument is recorded separately.

## All-n membership

When a large branch is inactive, the named component splice subfamily is the q subfamily. q has zero nuisance approximation and is compatible with the already certified common pair at every budget cell. Thus P/O/ab/M small-branch reductions no longer change the public pair.
