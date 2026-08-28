# Compatible Variance Tuples

Status: `FROZEN BEFORE HARD-FAMILY RESULT`

Let the frozen regularity tuple be `rho=(B0,v_-,v_+,c_rad)` with `B0>=3`, `0<v_-<=v_+<infinity`, and finite positive `c_rad`. The model simultaneously requires `|u|<=B0` and `E[u^2|X]=v`.

## Law-nonempty compatibility

The exact condition for the variance requirement and envelopes to admit at least one constant-variance treatment channel is

```text
v_- <= B0^2.
```

Necessity follows from `E[u^2|X]<=B0^2`. For sufficiency choose any `v0 in [v_-,min(v_+,B0^2)]`, set `pi=0`, and let `u=T` equal `+sqrt(v0)` or `-sqrt(v0)` with probability one half conditional on every `X`. Taking `beta=mu=epsilon=Y=0` supplies a legal PLM law. Thus equality `v_-=B0^2`, including the singleton `[B0^2,B0^2]`, is compatible and may not be deleted by definition.

If `v_->B0^2`, all law classes are empty. A positive lower theorem over such a tuple is not scientifically meaningful without an explicit convention; K4 may record this as a theorem-scope defect but may not edit the theorem.

## Positive-mean slack (not the compatibility definition)

The primary three-point route can support a nonzero mean range only if there exist `v0 in [v_-,v_+]`, `L>0`, and `M>0` with

```text
v0+M^2 <= L^2,
L M <= v0,
L+M <= B0.
```

This is a construction condition, not a redefinition of compatibility. In particular, a law-nonempty boundary tuple may fail positive-mean slack; that event belongs to the registered falsifier and can refute the universal target.

