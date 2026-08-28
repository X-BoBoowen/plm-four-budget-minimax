# R4-O01 Frozen Primary Construction Route

**Grammar-freeze time:** `2026-08-09T17:13:20.3253687+08:00`  
**Status at this prefix:** `CONSTRUCTION GRAMMAR FROZEN BEFORE WITNESS SEARCH`

## C1. Lowest-dimensional audit

### `d=1,m=1`

If `a=0`, the aggregate gradient is identically zero and no separation is
possible.  If `a!=0`, the only aggregate optimum has zero component residual
and zero component gradient.  There is no cyclic noninterpolation or
cross-component cancellation for rounding to break.  This case falls into the
epsilon-dominated gradient-like stability mechanism identified in the partial
falsifier and supplies no route-specific signal mechanism.

### `d=2,m=1`

The single sample gradient is always a scalar multiple of one vector `a`.
The aggregate loss depends on only the residual `a^T w-y`; its optimum has zero
component gradient.  Coordinatewise denominators can move a null component,
but the stationarity statistic depends only on that one residual.  Thus the
observable dynamics reduce to the preceding one-dimensional interpolating
mechanism and cannot realize a transverse basin escape in aggregate gradient.

### `d=1,m=2`

At an aggregate optimum, the two scalar component gradients satisfy
`g_1+g_2=0`, hence `g_2=-g_1`.  At frozen `w`, the periodic full-precision
second moment is the same at both positions; the rounded state is also driven
by the same squared input at both positions.  The periodic first moments are
opposites.  Consequently the leading frozen-`w` two-step drift cancels for
both full and rounded states.

This does not prove that every one-dimensional transient is stable.  It does
show why the surviving route needs a transverse stable manifold: in one
dimension the stable manifold of a hyperbolically unstable root is
zero-dimensional, while the mandatory first cyclic update is nonzero whenever
the component gradients at the aggregate optimum are nonzero.  An exact
all-time cancellation would be an additional invariant not supplied by the
frozen object.  The route therefore does not spend its one grammar on this
degenerate mechanism.

### `d=2,m=2` structural check

At an aggregate optimum `g_1+g_2=0`.  If the two sample directions are linearly
independent, both residuals and both component gradients must be zero, returning
to interpolation.  If the component gradients are nonzero, the two sample
directions are collinear and the aggregate stationarity dynamics are rank one.
Thus `d=2,m=2` cannot simultaneously provide full-rank noninterpolation and a
transverse basin direction.  The smallest grammar for the surviving
separatrix mechanism needs `d=2` and at least three samples; four samples are
used to leave enough exact cancellation degrees of freedom.

These are mechanism eliminations for the sole constructive route, not a global
nonexistence theorem for every imaginable low-dimensional orbit.

## C2. Frozen construction grammar

No data-driven or numerical result was observed before fixing the following
grammar.

### Dimension and data alphabet

- `d=2`, `m=4`, fixed cyclic order `1,2,3,4`.
- `w_0=(0,0)`.
- Every coordinate of `a_i` and every `y_i` lies in
  `D={-2,-1,-1/2,0,1/2,1,2}`.
- The aggregate optimum used by the certificate is `w_*=0`, enforced by the
  exact rational condition `sum_i y_i a_i=0`.
- The aggregate Hessian `1/4 sum_i a_i a_i^T` must be positive definite.

This is a finite data grammar.  Its finiteness alone is not a certificate and
does not authorize calling an unpruned brute-force non-hit a theorem.

### Optimizer parameters

The one parameter tuple is

```text
beta_1=0, beta_2=1/2, lambda=0,
epsilon=1/2, eta=1/4, t_0=4.
```

All values are rational and fixed independently of `T,M`.  Changing any of
them after a failed construction is forbidden.

### Slow-time period and exact full-precision object

At fixed `w`, write `g_i(w)=a_i(a_i^T w-y_i)` and take indices modulo four.
For each coordinate, the exact full-precision period-four second moment is

`v_i^*(w)=[8g_i(w)^2+4g_{i-1}(w)^2+2g_{i-2}(w)^2+g_{i-3}(w)^2]/15`.

The frozen period-four drift is

`H_0(w)=sum_{i=1}^4 g_i(w)/(sqrt(v_i^*(w))+1/2)`

coordinatewise.  A candidate must certify exactly:

1. `H_0(0)=0` in algebraic arithmetic;
2. the slow system `dot w=-H_0(w)` has a hyperbolic saddle at zero;
3. the actual full-precision cycle-boundary recursion from `w_0=0` lies on a
   proved stable invariant and yields `S_T^FP<=C T^-alpha`; and
4. there is a fixed remote attracting region whose aggregate gradient norm is
   bounded below by a rational `c_*>0`.

### Rounding-cell pattern family

All period-state values at `w=0` are rational before the square root.  Under
`beta_2=1/2`, their denominators divide a product of a power of two and `15`.
The non-dyadic binary remainders therefore have finite residue patterns modulo
the multiplicative period of `2` modulo the odd denominator.  The only allowed
uniform rounding certificate must:

1. list those finitely many mantissa residue classes;
2. prove every threshold and ties-to-even branch with a strict directed margin;
3. derive a transverse forcing `b_M` satisfying
   `|b_M|>=kappa 2^-M` for every `M` (or every `M>=M_0` plus separate small
   precisions); and
4. prove no residue class places the forcing on the full-precision stable
   manifold.

### Symbolic escape form

The only permitted recurrence certificate has the form

`x_{k+1}=(1+gamma/k)x_k + b_M/k + R_{k,M}`

in the unstable coordinate, with exact `gamma>0` and a directed bound on
`R_{k,M}` strong enough to prove escape by time at most `K 2^(M/gamma)`.
Since `M(T)=o(log_2 T)`, that escape time is `T^o(1)`; the remote-region
certificate must then imply `S_T^M>=c` uniformly.

### Immediate grammar stops

Stop this construction on any of:

- no exact `H_0(0)=0` identity in the fixed alphabet;
- only interpolation or rank-one aggregate geometry;
- a nonhyperbolic or stable full-precision drift;
- no exact full-precision invariant from the specified initialization;
- a mantissa residue with zero/benign transverse forcing;
- escape time requiring `2^(Omega(M))` with an unproved exponent or requiring
  `M=Theta(log T)`;
- no remote nonstationary attracting certificate;
- reliance on floating trajectories, an enlarged alphabet or a changed
  parameter tuple.

## C3. Construction execution state

Not yet executed at the grammar-freeze point.  Subsequent evidence must be
appended below this frozen prefix without changing Sections C1--C2.

## C4. Post-freeze construction execution

### Exact period equations

For a grammar member, define `g_i^0=-y_i a_i`.  The aggregate-optimum and
full-precision drift obligations at zero are the exact system

```text
sum_i g_i^0 = 0,
sum_i g_i^0/(sqrt(v_i^0)+1/2) = 0,
v_i^0 = [8(g_i^0)^2+4(g_{i-1}^0)^2
         +2(g_{i-2}^0)^2+(g_{i-3}^0)^2]/15,
```

coordinatewise, together with positive definiteness of
`sum_i a_i a_i^T` and a saddle sign condition on the Jacobian of `-H_0`.
These equations show that aggregate-gradient cancellation alone is not enough:
the four cyclic denominators impose a second, algebraic vector cancellation.

### Exact family A — pair symmetry

Consider the full-rank closed polygon

`g_1^0=u, g_2^0=v, g_3^0=-u, g_4^0=-v`

with linearly independent rational `u,v` and the order displayed.  Each
coordinate's squared-gradient sequence has period two.  Therefore
`v_1^0=v_3^0` and `v_2^0=v_4^0`, so `H_0(0)=0` exactly.

The same period-two identity holds for the rounded recurrence at **every**
mantissa precision: the inputs at positions one and three (and at positions two
and four) have identical infinite pasts in the period orbit, and deterministic
ties-to-even preserves equality.  Hence the rounded contributions cancel in
the same opposite pairs and `b_M=0` for every `M`.  This family passes the
full-precision cancellation but fails the mandatory transverse-forcing
certificate.

Other pair orderings that place an opposite pair at unequal positions do not
repair the mechanism for axis-separated independent `u,v`: each vector's two
contributions lie in its own independent direction, so full-precision
cancellation forces equality of their denominators; that equality restores
the same periodic-state symmetry and again removes rounded forcing.

### Exact family B — asymmetric triangular cycle with a zero fourth gradient

Take

```text
g_1^0=(1,0), g_2^0=(0,1),
g_3^0=(-1,-1), g_4^0=(0,0).
```

The raw gradients sum to zero and span two dimensions.  In coordinate one the
squared sequence is `(1,0,1,0)`, so the two nonzero contributions cancel.  In
coordinate two the period states at the positive and negative gradients are
respectively `3/5` and `4/5`.  Thus

`[H_0(0)]_2 = 1/(sqrt(3/5)+1/2)-1/(sqrt(4/5)+1/2) > 0`.

This exact strict inequality fails the full-precision drift obligation before
rounding is considered.  Scaling the two opposite coordinate-two gradients by
the same nonzero rational preserves the strict denominator ordering and does
not create cancellation.

### First unresolved implication

The two exact families expose the required non-symmetric balance:

- symmetry makes `H_0(0)=0` but also makes every rounded forcing zero;
- breaking that symmetry generically breaks `H_0(0)=0` before producing a
  usable saddle.

The route did not obtain a grammar member satisfying the algebraic
full-precision cancellation, hyperbolic-saddle condition and a proved stable
invariant simultaneously.  Without that member there is no legitimate object
on which to perform the finite mantissa-residue forcing audit or the escape and
remote-basin proof.

The alphabet makes the raw grammar finite, but it contains billions of data
tuples before exact algebraic pruning.  No theorem-preserving reduction to a
small list of algebraic sign cells was proved.  Therefore no enumerator was
written, and the absence of a witness in the two analytic subfamilies is not
called an exhaustive search or a nonexistence result.

## C5. Construction obligations status

| Obligation | Status | Evidence |
|---|---|---|
| Fixed rational constant-size instance | not met | no member survives all structural equations |
| Same instance for every `T,M` | preserved by grammar | no horizon-dependent choice introduced |
| Exact rounding-cell itinerary | not reached | no full-precision candidate to audit |
| Ties/exponent transitions | specified, not instantiated | exact quantizer envelope exists; no itinerary |
| Rounded invariant/recurrence | not met | pair-symmetric recurrence has zero forcing and is not a signal |
| Same-instance full-precision `S_T` rate | not met | no saddle stable-manifold certificate |
| Rounded iteration-level `S_T` lower bound | not met | no escape/remote basin certificate |
| Uniformity over every sublog schedule | not met | only the required escape-time template is registered |
| Constants `c,C,alpha,T_0` | not met | no construction theorem |
| Beyond one-step distortion | conceptually preserved | no claim was reduced to Gupta et al.; no positive certificate exists |

## C6. Primary-route verdict

`NO COMPLETE CONSTRUCTION WITHIN THE FROZEN GRAMMAR CAP`.

This is a route outcome, not a proof that the construction is impossible.  It
cannot trigger `KERNEL FAILED — CLOSE` by itself.  Because the falsifier was
partial and the construction lacks the required instance and certificates, the
candidate proceeds to the certificate audit as an inconclusive kernel.
