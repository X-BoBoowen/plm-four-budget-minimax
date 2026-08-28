# NORMGAP-K0 proof audit

## Twenty hostile checks

1. **Weak versus strong NP-hardness — fatal to G1 hardness.** PARTITION is
   compatible with a pseudo-polynomial projection DP.  No strongly NP-hard
   one-scalar bounded-coefficient problem was produced.
2. **Pseudo-polynomial algorithms — exact obstruction.** Forward counts and
   backward Gibbs messages use `O(dU)` states.
3. **Magnitude versus bit length — source caveat confirmed.** Matrix entries
   have `O(B+log d)` bits while `||A||` can be `2^{Theta(B)}`.
4. **Exact-real hidden power — unresolved model boundary.** Closed-form cube
   scores are exact in the source convention, but an arbitrary sampler need
   not be robust to finite precision.
5. **Oracle simulation cost — G2-C3 fatal.** Its posterior over circuit
   histories is not legally computable by the reduction.
6. **Support radius — passed syntactically.** Cube/product supports have
   `C=O(sqrt D)`; the failure occurs elsewhere.
7. **Rank one — preserved.** Every reward considered is one outer product.
8. **Norm scaling — source fails, bounded-weight G1 passes.** Passing norm is
   accompanied by loss of NP hardness.
9. **Penalty gap — not the bottleneck.** `beta=Theta(d)` makes nonsolutions
   exponentially lighter whenever the residual gap is one.
10. **Normalization constants — controlled.** Source mass uses a direct upper
    bound; G1 computes the finite exponential polynomial and log messages.
11. **Rare-event mass — G3 self-defeating.** Polynomial energy range forces
    any constantly amplified atom to have at least `exp(-poly)` base mass.
12. **Wasserstein rounding — exact.** The squared margin is one and the loss is
    `epsilon^2=1/16`.
13. **Arbitrary/adaptive queries — G3 fatal.** A near-full-noise query reveals
    the hidden first moment; no grid non-hit argument is used.
14. **Numerical precision — explicit.** G1 uses log-sum-exp with per-stage
    error allocation; G3's detectable signal needs polynomial precision.
15. **Computation versus sample/query complexity — separated.** Source and H1
    are runtime reductions; G3 would be query complexity but fails.
16. **Hardness hidden in the base — rejected.** Easy clean sampling is not
    enough; score simulation is independently audited.
17. **Special-case DP overclaim — rejected.** No arbitrary-base algorithm is
    stated.
18. **Closest theorem collision — no positive collision.** Koehler H.1 is the
    large-spike ancestor; Xun--Price uses approximate rather than exact scores;
    Mikulincer--Sohn is a structured Ising positive regime.
19. **Most likely failure of the desired theorem route.** A single bounded-
    energy scalar residual cannot simultaneously encode many strong-NP
    constraints and retain a constant Gibbs separation while the base score
    remains easy.
20. **Independent verification route — passed for the negative disposition.**
    The DP is derived both from forward projection counts and backward
    conditional messages; finite enumeration checks both.  The G3 failure is
    derived both from the energy-amplification inequality and from an explicit
    exact score formula for the symmetric two-component case.

## Quantifier audit

The desired theorem quantifies over every legal base distribution, but a lower
bound needs only one legal hard family.  Failure of the three frozen families
does not prove a universal algorithm.  Conversely, G1 tractability does not
refute existence of some other hard base.  These quantifiers force Terminal D,
not Terminal B or a claim that the norm-gap theorem is false.

## Arithmetic audit

- `exp(-lambda s^2)` is generally transcendental; exact DP output is a finite
  symbolic exponential polynomial, not a rational number.
- Sampling uses approximate log messages, with joint TV bounded by the sum of
  conditional errors.
- Floating-point enumeration is only a regression check.  General statements
  rely on the analytic stability proof.
- A conventional exact-real score oracle and a bit-cost tolerance oracle are
  distinct access models.  No claim silently crosses between them.

## Paper-bar audit

The surviving exact content is a source-mechanism diagnosis plus a standard
pseudo-polynomial algorithm and two candidate obstruction certificates.  It
does not close the arbitrary-base norm gap and is below the stipulated
positive hardness/algorithm bar.

