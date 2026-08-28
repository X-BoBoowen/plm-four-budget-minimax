# Multidimensional Gradient-Gap Design Specification

## Candidate statement and evidentiary status

For `L0,L2>0`, the candidate is

```text
||grad f(x)||_2^2
 <=(L0/L2)[exp(2L2(f(x)-f_*))-1].                 (GG-d)
```

Status: `CANDIDATE STRUCTURAL PRECURSOR — NOT PROVED — NOT EXECUTED`.
PD2 gives this statement no theorem credit.

## Why K0's argument does not generalize directly

K0 used the connected component of `{f'>0}` or `{f'<0}` containing the
point. On that interval the sign selects a direction in which `f` decreases,
and a finite endpoint or an integrable tail supplies a sequence with
`f'->0`. In dimension at least two there is no scalar sign component, no
total order on points, and no fixed ray on which the vector gradient remains
aligned with displacement. Applying K0 coordinatewise would ignore mixed
Hessian entries and would not control the Euclidean norm.

## Sole designed route: normalized negative-gradient curve

Away from the critical set, freeze the curve equation

```text
gamma'(s)=-grad f(gamma(s))/||grad f(gamma(s))||_2,
gamma(0)=x.
```

The future route must discharge exactly these obligations:

1. **Local regularity.** Derive local Lipschitz continuity of `grad f` on a
   compact convex neighborhood from linewise absolute continuity, continuity
   of the gradient, and the a.e. Hessian bound. Then justify a local solution
   of the normalized ODE away from zeros.
2. **Continuation.** Use unit speed, rather than a compact sublevel set, to
   rule out spatial escape in finite curve length. A finite maximal time must
   either reach the critical set or admit continuation.
3. **Dissipation identity.** Justify the a.e. chain rules needed for
   `d f(gamma(s))/ds=-||grad f(gamma(s))||` and for the derivative of the
   gradient norm.
4. **Vanishing sequence.** If the curve is infinite, show that a gradient
   norm bounded below on a tail would force `f` below its finite infimum.
   The required conclusion is only a sequence with norm tending to zero, not
   an attained critical point or a compact limit set.
5. **Scalar comparison.** Apply the critical Riccati transform along this
   curve and pass to the vanishing sequence without assuming monotonicity of
   the norm.

## Pathology matrix

| Pathology | Required treatment |
|---|---|
| Noncompact sublevel | Unit-speed continuation; no compactness assumption |
| Infimum not attained | Use only `f>=f_*` and a vanishing-norm sequence |
| No critical point | Infinite normalized curve is allowed |
| Finite spatial escape | Must be excluded by unit speed and ODE continuation |
| Gradient rotation | Harmless for `(GG-d)` only; not for Adam's EMA bridge |
| A.e. Hessian | All norm and function chain rules must be a.e.-valid |

## Breakthrough classification rule

The route is classified as a **routine precursor only if** Obligations 1--5
follow from standard ODE and absolutely-continuous-chain-rule facts with no
new geometric invariant. If native regularity does not justify any one of
them, `(GG-d)` becomes an independent fatal point and PD2 fails the
single-breakthrough gate.

Even if `(GG-d)` holds, it provides only

```text
||grad f(x)||=O(exp(L2[f(x)-f_*]))
```

at a fixed gap. That cap is exponential in `kappa`; it does not yield the
polynomial `T_F03`, does not align current gradient with momentum, and does
not control coordinatewise second-moment memory. It therefore cannot be the
central positive signal.

## PD2 design verdict

The normalized-curve route is sufficiently precise to be a conditional
routine precursor, but it supplies none of the missing polynomial EMA
control. No proof is attempted here. The controlling PD2 obstruction arises
later in the frozen energy/closure interface, independently of whether
`(GG-d)` is ultimately true.
