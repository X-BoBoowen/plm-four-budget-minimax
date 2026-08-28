> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# CA-F03-K0 Adversarial Reviewer-2 Audit

## Verdict

`ACCEPT THE FAMILY-LOCAL C-P CERTIFICATE; REJECT EVERY FULL-CLASS
EXTRAPOLATION.`

## Hostile attacks and resolutions

1. **The clipped endpoints may violate the class.** They do not: `g` is
   continuous, locally AC, and the missing classical Hessian occurs only at
   two points.
2. **The primitive may not have the claimed gap.** `cos a=exp(-kappa)` gives
   the exact endpoint value `kappa`, while the global minimum is zero.
3. **`(GG)` may assume a monotone gradient or attained minimizer.** The sign-
   component proof assumes neither; unbounded components use integrability
   and a sequence with gradient tending to zero.
4. **Equality on one family does not prove `(GG)`.** Correct. `(GG)` is proved
   independently; family equality is only an extremality audit.
5. **The first step might leave the domain or skip stationarity.** The domain
   is all of `R`; the step is below `1/704` and moves inward.
6. **The recurrence may be uncorrected Adam.** Both analytic weights and code
   use `1-0.9^t`, `1-0.999^t`; an uncorrected mutant fails the test.
7. **`mhat<=sqrt(vhat)` is not true for arbitrary sequences.** The proof uses
   the special pre-hit nonincreasing positive sequence and stochastic
   dominance of the longer-memory second-moment weights. It is not claimed
   generally.
8. **Initial `M^2` contaminates `v` exponentially long.** Its decay time is
   explicitly charged as `t_0=ceil(4000kappa)`, using
   `0.999^t M^2<=exp(-2kappa)`.
9. **Each dyadic drop could restart the same problem.** After a drop by two,
   `3000` iterations reduce the previous variance cap from `8G'^2` below the
   new normalized `2G'^2` cap.
10. **Diminishing steps could prevent final travel.** On active phases the
    direction exceeds `1/4`; using the smallest step before `P_0` still
    permits the entire distance in fewer than `104000(1+kappa)^2` active
    iterations.
11. **Locator values are not certified.** Agreed and explicitly enforced.
    The C-P proof does not cite them.
12. **The result could be sold as CA-F03.** It cannot: order, positivity,
    one-dimensional tangent geometry, and clipped endpoints are essential.

## Strongest remaining rejection sentence

“The extremal clipped-tangent witness is unusually benign for Adam because
one normalized inward step collapses its exponential gradient and the
trajectory remains positive and ordered; surviving this family says nothing
about multidimensional sign conflict or arbitrary critical geometry.”

## Reviewer terminal recommendation

Use only
`EXTREMAL FAMILY HAS POLYNOMIAL HITTING TIME — LOCAL MECHANISM SIGNAL ONLY`.
Do not authorize a full proof automatically. If the PI values the mechanism,
the only eligible next action is design of a separate full-class `CB-F03`
central-lemma probe.

