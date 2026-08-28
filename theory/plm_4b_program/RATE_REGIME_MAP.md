# Rate-Regime and Phase Map

Status: `CONSEQUENCES OF THE VALIDATED RATE; NO NEW MINIMAX CLAIM`.

The rate is `q+X`, with

\[
X=(a+s^2)(b+t^2)+(s\wedge t)^2+t(a\wedge t)+s(b\wedge s).
\]

Since all summands are nonnegative, this sum is, up to a universal factor,
the largest of its component mechanisms. The map below is therefore a
genuine dominance map rather than a relabeling of estimators.

## Cross-orientation phase boundaries

| Region | O orientation | P orientation | Interpretation |
|---|---:|---:|---|
| `a<=t`, `b<=s` | `at` | `bs` | both approximation errors are below opposing stochastic capacity; local product intuition is recovered |
| `a>t`, `b<=s` | `t^2` | `bs` | outcome approximation is capacity-saturated; propensity approximation is not |
| `a<=t`, `b>s` | `at` | `s^2` | propensity approximation is capacity-saturated; outcome approximation is not |
| `a>t`, `b>s` | `t^2` | `s^2` | both oriented interactions saturate |

Within every row the common stochastic term has its own boundary:
`M=s^2` when `s<=t`, and `M=t^2` when `t<=s`.

## Source/anchored mechanisms

Expanding `AB` yields

\[
AB=ab+a t^2+b s^2+s^2t^2.
\]

Together with `q` and `M`, these are the anchored/source mechanisms. The
last product `s^2t^2` is never larger than `M` on `[0,1]^4`, but retaining
the factorized form shows how the two learner radii enter the source upper
architecture.

## Representative dominance rays

- **Parametric:** all four nonparametric terms are `O(q)`; the rate is `q`.
- **Approximation product:** `ab` dominates the other components; the rate is
  `q+ab`.
- **Shared stochastic ambiguity:** `M` dominates; the rate is
  `q+(s wedge t)^2`.
- **O-interaction:** `b=s=0` and `a=t=r` with `r^2>>q` gives
  `X=r^2+r^3`, so `O` dominates.
- **P-interaction:** `a=t=0` and `b=s=r` with `r^2>>q` gives the independent
  mirror-order rate `r^2+r^3`, certified by a different hard family.
- **O saturation:** `b=s=0`, `a` bounded below, and `t->0` with `t^2>>q`
  gives `X asymp t^2`, not `at asymp t`.
- **P saturation:** `a=t=0`, `b` bounded below, and `s->0` with `s^2>>q`
  gives `X asymp s^2`, not `bs asymp s`.

The positive-thickening corollaries perturb the two exact-zero illustrative
faces without changing their orders.

## Polynomial-order failure if truncated terms are deleted

Take `r_n=n^-1/8`, `a=t=r_n`, and `b=s=0`. Then `q=n^-1/2`,
`AB=r_n^3=n^-3/8`, and `O=r_n^2=n^-1/4`. The formula without O predicts
order `n^-3/8`, whereas the true rate is order `n^-1/4`; the ratio is
`n^1/8`. The P sequence `b=s=r_n`, `a=t=0` gives the same polynomial gap
through the independently proved P orientation.

## What “product-rate intuition” gets right and misses

It is correct orientation-by-orientation below capacity: `O=at` when
`a<=t`, and `P=bs` when `b<=s`. It is incomplete as a global account because
it neither encodes the opposing-capacity cutoff nor distinguishes the four
budgets. The coarse two-total-radius product
`(a+s)(b+t)` can be polynomially too large in saturation regimes, while the
anchored expression `AB+M` can be polynomially too small on the O/P rays.
The four-budget law identifies which failure is present.

