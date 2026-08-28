# Frozen Central Energy and Bridge Specification

## Status

`ASPIRATIONAL / UNPROVED / NOT EXECUTED`. This file specifies and audits one
candidate only. It is not a proof of a descent inequality or of `CA-F03`.

## Frozen history and progress quantities

For the immutable bias-corrected trajectory, put

```text
D_t=diag(sqrt(vhat_t)+epsilon),
q_t=D_t^{-1}mhat_t,
s_t=-eta_t q_t,
P_t=<g_t,D_t^{-1}g_t>.
```

The current-gradient/momentum mismatch charge is

```text
U_t=sum_i (mhat_{t,i}-g_{t,i})^2/
          (sqrt(vhat_{t,i})+epsilon).
```

The unique two-scale second-moment potential is

```text
Psi_t=eta_t sum_i sqrt(vhat_{t,i})
      +[1/(2L2)]sum_i log(1+(L2/L0)vhat_{t,i}).
```

The first term is the only frozen reserve capable of responding on the raw
EMA scale at the first update; the second records an exponential gradient
scale logarithmically. Both have function-value units and use only observed
history and declared constants.

## Unique energy and numerical constants

Freeze

```text
A=1/16,
B_t=eta_t/64,
E_t=f(x_t)-f_*+(1/16)Psi_t+(eta_t/64)U_t,
c=1/256,
C=2^16.
```

The one and only candidate bridge is

```text
E_{t+1}-E_t
 <=-(eta_t/256)P_t+2^16 L0 d eta_t^2.             (CB-d)
```

No coefficient may be selected after a residual is observed.

## Obligations internal to `(CB-d)`

One certificate would have to control simultaneously:

1. the exact `t=1` update and bias corrections;
2. the debt
   `eta_t[P_t-<g_t,D_t^{-1}mhat_t>]_+` under arbitrary sign conflict;
3. rotation of the full gradient vector between consecutive iterates;
4. coordinatewise denominator changes with nonseparable Hessians;
5. the line-segment function remainder under the a.e. critical growth law;
6. exponential starting gradients allowed by `(GG-d)`;
7. fixed `beta1=0.9` and `beta2=0.999` memory scales;
8. arbitrary dimension without a supplied `sqrt(d)`-safe segment.

The bridge may not cite sign agreement, a gradient maximum, a monotone norm,
a safe segment, a compact/invariant sublevel, separability, or radial
symmetry.

## Required horizon closure

Because the energy is nonnegative, direct summation would give

```text
(1/256)sum_{t<=T} eta_t P_t
 <=E_1+2^16 L0 d sum_{t<=T}eta_t^2.               (S)
```

For the bridge to be representative, the following must then be routine:

- bound the right side by a polynomial in
  `(d,1+kappa,R,Delta)` compatible with `T_F03`;
- if every `||g_t||>epsilon`, lower-bound the left side enough to contradict
  that polynomial budget;
- perform only bias-correction identities, harmonic sums, a
  weighted-average-to-minimum conversion, and ceiling arithmetic.

Any separate early-transient theorem, denominator-envelope theorem,
invariant region, segment-safety result, or rotation-control lemma is
forbidden as a second bridge.

## Frozen scaling audit: decisive design obstruction

The already certified K0 family is a legal special history. At its initial
point,

```text
vhat_1=M_kappa^2,
U_1=0,
eta_1=1/[64(1+kappa)],
M_kappa=sqrt(exp(2kappa)-1).
```

Consequently the frozen positive fast-scale term in `E_1` contains

```text
(1/16)eta_1 M_kappa
=M_kappa/[1024(1+kappa)],
```

which is exponential in `kappa`. The logarithmic part is only linear in
`kappa`, but it cannot remove the positive fast-scale reserve. Thus (S) does
not close the polynomial immutable horizon by routine summation, even on the
already understood legal family.

This is not a counterexample to `(CB-d)` or to `CA-F03`. It is a mismatch
between the frozen one-step bridge and its promised post-bridge proof stack.

## Why the apparent repairs are independent mechanisms

- **Begin after a burn-in:** proving a uniform multidimensional burn-in that
  compresses current gradients and both EMA memories under rotation is a new
  trajectory theorem, not routine summation.
- **Delete the fast-scale potential:** then the raw first-step progress term
  can be exponentially larger than the log-scale energy change; the design
  loses its only pre-registered reserve.
- **Use a negative mismatch or second-moment term:** the energy loses its
  lower bound and requires a new coercivity/invariant theorem.
- **Saturate `P_t` or weaken `c`:** this changes the frozen bridge and still
  requires a new conversion from saturated progress to stationarity.
- **Invoke K0 first-step compression:** K0 relies on one-dimensional order,
  positivity, and the exact tangent cell, none of which holds in the full
  class.

Therefore a full-class proof program would need at least two nonstandard
components: an early exponential-scale/rotation-safe compression or
coercivity mechanism, and the later EMA/current-gradient progress bridge.
The single-bridge promise is not met.

## Design disposition

`POSITIVE REPRESENTATIVENESS FAILS BEFORE EXECUTION.` The energy and constants
remain frozen as audit evidence; they may not be replaced in PD2. No
mathematical route, checker, or trajectory was executed.
