# SOURCE-RESET-R4 Parameter-Sanity Audit

The Cards were frozen before this audit. A contradiction kills the immutable Card; no repaired formula or successor is permitted.

## R4-C01

### Boundary table

| Check | Result |
|---|---|
| `d=1` | applicable and decisive |
| `K=1` | reduces to global score stability; no relative-mode content |
| zero score error | would require exact reverse process, subject to early stopping/discretization |
| infinite samples | removes score-estimation error but not basin topology |
| `w_min -> 0` | right side becomes vacuous as required |
| `Delta/sigma` at threshold | separation term is order one; no useful claim |
| `t0 -> 0` | source regularity can diverge; Card allowed vacuity |
| `T -> infinity` | **fatal: all OU-smoothed finite mixtures approach one Gaussian, so K stable score basins cannot persist** |
| units | `sqrt(E_a)` can have mass units under normalized OU time; no independent unit contradiction |

### Exact analytic contradiction

Take `d=1`, `K=2`, equal weights, variance `sigma^2=1`, and means `+8,-8`. The initial separation is `Delta/sigma=16`, satisfying the Card's `8 sqrt(log(K/w_min)) = 8 sqrt(log 4)` condition. Under the standard OU forward process, at time `t` the mixture has means `+/- m_t` with `m_t=8e^{-t}` and common variance `v_t=e^{-2t}+(1-e^{-2t})=1`. A symmetric equal-variance two-Gaussian mixture is bimodal only when `m_t^2>v_t`; it is unimodal when `m_t^2<=v_t`. Thus the two score basins merge at `t_merge=log 8`. Choosing the source-admissible horizon `T=3>log 8`, the Card's required `K` stable basins `C_a(t)` do not exist throughout `[t0,T]`.

This is not a numerical observation. It is a closed-form topology change within the Card's quantified class. The central quantity and theorem conclusion become undefined before the reverse trajectory starts from `T`.

**G2 disposition:** `KILL — ANALYTIC CONTRADICTION`. No moving-cell repair, truncated-horizon repair, component-label replacement, or successor Card is allowed in R4.

## R4-C02

| Check | Result |
|---|---|
| `n=1` | routing is trivial; theorem consequence has no MoE advantage but is consistent |
| `d=1` | the source's two non-collinear unit discriminative patterns are generally inadmissible; not a legal attack |
| `l=n` | routing selects every patch; advantage disappears but statement is consistent |
| zero stochastic noise/infinite batch | becomes deterministic coupled gradient dynamics; no contradiction |
| infinite samples | removes sampling error but not router--expert coupling |
| separation -> 0 | source `delta` and resource bounds diverge; Card does not claim uniformity |
| exact top-k tie | Gaussian initialization makes initial ties null events, but an explicit deterministic tie rule is still required in any proof |
| initialization failure | confidence factors may legitimately depend on `m` and `tau`; no immediate sign contradiction was certified |
| quantifier order | `T=N/B` is fixed before the random trajectory; event is over initialization/data/minibatches and must hold uniformly for `t in [T',T]` |

The immutable statement survives symbolic boundaries. Its main unresolved issue is not a scalar inconsistency but whether a finite falsifier can represent the universal stochastic-dynamical event.

**G2 disposition:** `PASS`.

## R4-C03

### Exact finite sign-reversal construction

Use a scalar logistic classifier with four logit levels `+a,-a,+b,-b`, where `a=log 4` gives probabilities `0.8,0.2` and `b=log(3/2)` gives `0.6,0.4`. For each probability level create two observable subtypes that the classifier maps to the same logit and the same entropy/update gradient. Give all eight subtypes equal source mass.

Define two invariant conditional-label worlds by swapping the subtype conditionals within each probability group:

| prediction `q` | World A subtype conditionals | World B subtype conditionals | source average |
|---:|---|---|---:|
| 0.8 | `(1,0.6)` | `(0.6,1)` | 0.8 |
| 0.2 | `(0,0.4)` | `(0.4,0)` | 0.2 |
| 0.6 | `(1,0.2)` | `(0.2,1)` | 0.6 |
| 0.4 | `(0,0.8)` | `(0.8,0)` | 0.4 |

Both worlds are perfectly source-calibrated. In each world retain `P(Y|X)` from source to target (pure covariate shift). At target time, put subtype weights `(3/4,1/4)` within every prediction group, and increase the total mass of the high-entropy `q in {0.6,0.4}` groups relative to the low-entropy groups. The observable entropy shift is identical in the two worlds. Entropy matching increases `|theta|` to reduce the excess high entropy, so its update direction is the same.

For logistic cross-entropy, the derivative at an atom is `(q-r)z`. In World A the four group contributions are negative: `-0.1a,-0.1a,-0.2b,-0.2b`; increasing `theta` lowers target risk. In World B they are positive: `+0.1a,+0.1a,+0.2b,+0.2b`; the identical update raises target risk. The construction remains valid with infinite source/target samples and zero calibration error.

Therefore entropy marginal, calibration, covariate-shift invariance, smoothness, and the no-label access model do not determine the sign of the target-risk derivative. Preventing the pair requires subtype/group information, localized discrepancy, or a label-conditioned monotonicity assumption, any of which changes the frozen theorem.

**G2 disposition:** `KILL — EXACT FINITE OBSERVATIONAL-SIGN CONTRADICTION`.

## Summary

| Card | G2 result | Decisive evidence |
|---|---|---|
| R4-C01 | KILL | legal OU horizon destroys the K-basin object |
| R4-C02 | PASS | no legal scalar/boundary contradiction found |
| R4-C03 | KILL | eight-atom calibrated pair reverses risk-gradient sign |
