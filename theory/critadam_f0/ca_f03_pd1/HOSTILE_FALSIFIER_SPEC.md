# Frozen Hostile Falsifier Specification

## Identity

- Route: `HF-1 — one-dimensional saturating-Riccati overshoot/trap`.
- Priority: first in any future execution.
- Status: frozen specification; not constructed or executed.
- Replacement rule: no second family, repaired suffix, changed asymptotic,
  or fallback to the verified GD hard family.

## Frozen representation

The only allowed representation is a piecewise-analytic derivative field
`g_M=f'_M` assembled from cells satisfying

```text
g'_M(x)=sigma_j[L0+L2 g_M(x)^2],  sigma_j in {-1,+1},
```

on nonconstant cells, joined to analytic transition or flat cells only when
needed for full-domain finiteness, lower boundedness, and `C1` matching.
Every join must preserve local absolute continuity and the a.e. Hessian
inequality. The primitive is fixed by integration and a harmless additive
constant.

The parameter semantics are immutable:

```text
L0,L2,Delta fixed; kappa=L2Delta>=10 fixed;
(f_M,x_{1,M}) in F2(L0,L2,Delta);
|g_M(x_{1,M})|=M and M->infinity.
```

## Intended dynamic certificate

Had the legality gate passed, the route would seek exactly one of the
following equivalent kill outputs, with preference for an analytic
alternating-gradient corridor:

1. `|g_M(x_t)|>epsilon` for every `1<=t<=T_F03`;
2. a certified hitting time `>=exp(c kappa)` for an explicit `c>0`;
3. a forward-invariant fixed, periodic, or alternating-gradient trap outside
   the epsilon-stationary set;
4. a lower bound on post-overshoot recovery time strictly exceeding `T_F03`.

The recurrence state would be
`(x_t,m_t,v_t,t)` with the exact bias corrections and frozen schedule. No
autonomous approximation may replace the explicit time coordinate.

## Ten mandatory independent certificates

Any future negative result would have to certify:

1. full-domain finite, lower-bounded, `C1` primitive;
2. locally absolutely continuous derivative;
3. `|g'_M|<=L0+L2g_M^2` almost everywhere;
4. `f_M(x_{1,M})-inf f_M<=Delta` for the same fixed `Delta`;
5. genuinely critical behavior, with no `M`-uniform subcritical
   `rho<2` constants;
6. exact Adam recurrence or a certified forward invariant;
7. nonstationarity through the complete frozen horizon;
8. no `0/0`, zero-step, domain exit, undefined value, or other generic
   pathology;
9. vertical-scaling consistency;
10. a direct quantifier map from one certified class member to falsity of the
    uniform `CA-F03` claim, without a universal-Adam extrapolation.

## Pre-execution legality result

The family fails before construction. Saturating-cell height accounting gives

```text
Delta >= [1/(2L2)]log(1+L2M^2/L0),
```

so fixed `L0,L2,Delta` forces

```text
M<=sqrt[(L0/L2)(exp(2kappa)-1)].
```

Therefore no member sequence can satisfy the frozen `M->infinity`
requirement. This is a family-design incompatibility, not an executed
counterexample result and not evidence that `CA-F03` is true.

## Forbidden repairs

The route may not switch to `kappa->infinity`, let `Delta` vary with `M`, use
a proper-domain pole, abandon lower boundedness, settle for one first-step
increase, replace exact Adam by a limiting recurrence, or use a finite
numerical non-hit. Because the only family cannot pass legality, its future
execution budget is zero under this design.

