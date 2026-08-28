# First-Step Risk Specification

## Purpose and evidentiary limit

This is the mandated zero-cost logic audit used to decide whether PD1 has a
legal target. It neither constructs a counterexample nor proves or disproves
`CA-F03`.

## Exact first update

Bias correction gives, identically,

```text
mhat_1=g_1,   vhat_1=g_1^{odot 2},
(x_2-x_1)_i=-eta_1 g_{1,i}/(|g_{1,i}|+epsilon).
```

Thus the first direction contains no EMA history and is independent of
`beta1,beta2`. This removes any momentum-based protection before the first
move. It does **not** remove normalization: every coordinate displacement is
strictly smaller than `eta_1`, and
`||x_2-x_1||_2<=sqrt(d)eta_1`.

## Fixed-gap feasibility check required by the hostile design

The frozen hostile route asks for fixed positive `L0,L2,Delta`, fixed
`kappa=L2Delta>=10`, and `|f'_M(x_{1,M})|=M->infinity`. Before allocating any
construction budget, the family must pass the following comparison
obligation.

For a one-dimensional candidate with `g=f'`, the fastest class-permitted
gradient ramp between `0` and `M` saturates
`|g'|=L0+L2g^2`. Its least associated objective-height expenditure is

```text
Integral[0,M] u/(L0+L2 u^2) du
  = [1/(2L2)] log(1+L2 M^2/L0).
```

A full-domain lower-bounded candidate starting at height at most `Delta`
must therefore satisfy the design-feasibility inequality

```text
[1/(2L2)] log(1+L2 M^2/L0) <= Delta,
M^2 <= (L0/L2)(exp(2kappa)-1).
```

This is recorded as a comparison check on the requested family, not as a new
project theorem. Its decisive design consequence is that the prescribed
fixed-`kappa` limit `M->infinity` has no admissible parameter sequence. The
bound may be exponentially large in `kappa`; it is nevertheless finite when
the three class constants are fixed.

## Safe-displacement risk

Riccati comparison near a large derivative has a local phase scale of order

```text
1/(L2 |g_1|).
```

The frozen `eta_1=epsilon/[64L0(1+kappa)]` does not adapt to the realized
`|g_1|`. Consequently a legal derivative near the finite exponential cap can
still make the proposed first-step analysis delicate. This is a risk signal,
not a failure certificate: coordinate normalization caps the actual move,
and a full theorem concerns stationarity at any time through `T_F03`.

## Why one objective increase is insufficient

An increase at `t=1` does not preclude later return, denominator adaptation,
momentum reversal, or an epsilon-stationary iterate before the declared
horizon. A legal falsifier must add one of:

- a forward-invariant nonstationary corridor;
- an exact fixed point, periodic orbit, or alternating-gradient trap;
- a monotone recurrence that stays outside the epsilon-stationary region;
- a certified minimum recovery time exceeding `T_F03`.

It must also certify all class, gap, full-domain, recurrence, and scaling
conditions independently. Numerical overshoot or a large first gradient is
only a locator signal.

## Design disposition

The first-step risk is real, but the specific fixed-`kappa`, `M->infinity`
family demanded by PD1 fails its pre-construction feasibility check. The
finite exponential cap cannot be silently replaced by a `kappa->infinity`
sequence or by `M` approaching the cap; either would be a different frozen
family.

