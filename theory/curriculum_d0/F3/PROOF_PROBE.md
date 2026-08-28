# F3 proof probe

## Exact invariant and transverse block

Because every neuron is updated by the same residual and its own identical
parameters, the identical-neuron diagonal is invariant under every curriculum.
For width `m`, input dimension `d`, it has dimension `d+2` and codimension
`(m-1)(d+2)`.  It therefore has probability zero under any initialization law
absolutely continuous with respect to Lebesgue measure.

Along that diagonal let `z=w^T x+b>0`, `u=(x,1)`, and
`r=m a z-y`.  On each of the `m-1` zero-sum neuron modes, the exact derivative
of one sample update is

```
M_i = [[1,             -eta r u^T],
       [-eta r u,      I_{d+1}   ]].
```

When `z<0`, the block is the identity.  At `z=0` the selected map has a
one-sided derivative but no common two-sided Jacobian, so no spectrum is
claimed there.  Width only repeats this same standard-representation block
`m-1` times; it does not create a new eigenvalue law by itself.

## Order-dependent transverse certificate — EXACT PROOF

Use width `m=2`, `d=1`, identical initial neurons
`(a,w,b)=(1/2,-1,1/2)`, data `A=(-1,0)`, `B=(0,-1)`, `eta=1/2`, and two
epochs.  Exact rational multiplication gives the characteristic polynomial of
the `ABAB` transverse product

```
p_AB(t)=t^3-(8322801/8388608)t^2
        -(25928678327457/2251799813685248)t
        +6485682803873/1125899906842624.
```

Its Sturm sequence has three roots in `(-1,1)`.  The `BABA` product has

```
p_BA(t)=t^3
 -(2292540330501211189064379/604462909807314587353088)t^2
 +(4508354589390222967649662930521729909745937822073/
   1461501637330902918203684832716283019655932542976)t
 -(113572220853940195746418113428004357417071555977/
   365375409332725729550921208179070754913983135744).
```

Sturm counting gives two roots in `(-1,1)`, while
`p_BA(2)<0<p_BA(3)`, certifying a third root in `(2,3)`.  Thus the finite
transverse product is strictly contracting for one order and expanding for the
other.  The exact gate audit shows `ABAB` becomes inactive on its final visit,
whereas `BABA` stays active throughout; this is an order/gate coupling, not a
floating-point conclusion.

This certificate is only a derivative statement on a measure-zero invariant
manifold.  It does not certify an open near-diagonal tube, long-time nonlinear
behavior, a width-dependent probability boundary, or persistent distinct
terminal functions under a natural continuous initialization.

## Coverage facts

Permutation equivariance is exact.  Width three gives two copies of the same
transverse block.  Separate exhaustive finite runs over the displayed `2!`,
`3!`, and `4!` curricula found exact order-dependent risks even when the gate
path was common; those are fixed-cell noncommutativity and are not credited as
an activation-access result.

