# Exact Regularity Strata

Let `rho=(B0,v_-,v_+,c_rad)` satisfy the frozen numerical declaration `B0>=3`, `0<v_-<=v_+<infinity`. Every law also has `|u|<=B0` and a distribution-specific constant `E[u^2|X]=v in [v_-,v_+]` almost surely.

## Stratum E — empty

```text
E={rho: v_->B0^2}.
```

For every candidate law and almost every `X`, `E[u^2|X]<=B0^2`, while the variance declaration requires `E[u^2|X]=v>=v_->B0^2`. This is impossible. Hence every `P_rho(Gamma)` is empty.

The frozen Q1 definition does not specify a statistical convention for `sup` over an empty law class. Under extended-real order `sup empty=-infinity`, which is not a risk; assigning zero is a separate convention. The clean theorem formulation must explicitly restrict to compatible tuples and nonempty pairs. E receives no upper, lower, rate, or scientific credit.

## Stratum S — variance-envelope saturation

```text
S={rho: v_-=B0^2}.
```

Although `v_+` may exceed `B0^2`, every nonempty legal law has `v<=B0^2`, hence `v=B0^2`. Conditional saturation and the treatment envelope force `u=+-B0` equiprobably and `pi=0` almost surely. Thus S is nonempty but structurally degenerate, not empty.

## Stratum I — strict interior

```text
I={rho: 0<v_-<B0^2}.
```

Choose `v0=v_-`. The construction in `INTERIOR_SLACK_FEASIBILITY.md` supplies a tuple-dependent `M_rho>0` and one fixed three-point support for every `|m|<=M_rho`, with exact residual variance `v0` and both envelopes. Conversely, if any legal fixed-variance channel admits a nonzero conditional mean while respecting the frozen envelopes, its variance cannot equal `B0^2` by the saturation proof. Since it must lie in the interval, the interval contains a value below `B0^2`, which is equivalent here to `v_-<B0^2`.

## Partition theorem

E, S, and I are pairwise disjoint and exhaustive under `v_->0`. Their meanings are distinct:

```text
E: no laws;
S: laws exist, but every propensity is zero and the rate is parametric;
I: at least one legal interior variance supports a uniform nonzero propensity-mean interval.
```

Recommended compatibility declaration: `v_-<=B0^2`, together with an explicit restriction of the outer pair set to pairs having nonempty law classes. This recommendation is not a manuscript edit.

