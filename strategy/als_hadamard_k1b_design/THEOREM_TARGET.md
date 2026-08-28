# ALS-HADAMARD-K1B candidate theorem target

**Label:** `TARGET ONLY — UNPROVED — NO CREDIT — NO EXECUTION AUTHORIZED`.

## 1. Frozen setting and quantifiers

Fix one admissible dyadic integer `L`. For every sufficiently large
`b=4^m` with `L|b`, set

`ell=2^(b/L)`, `r=2 ell b`, and `k=ell b^2`.

Let `Phi` be the original unregularized sequential unique-solve ALS full
sweep in order `P->Q->R`. Let `M` be the exact block-supported positive-loss
fixed manifold already certified in K1. All statements below concern the
quotient by the two continuous CP scalings per column, with one locally fixed
sign/permutation copy. No other refactorization tangent direction is removed.

## 2. Aspirational positive theorem

The future positive terminal would have to produce, not assume:

1. a balanced quotient chart with condition number at most an explicit
   polynomial `K_ch(r,b,k)`;
2. a specified patch `M_0` of the quotient fixed manifold and a noncircular
   retraction `pi:U->M_0` whose differential at the Walsh point is the induced
   projection `J_*`;
3. an adapted normal error `z(x)` and norm `||.||_*` polynomially equivalent
   to balanced Frobenius distance;
4. explicit constants `C_L<infinity`, `A_L<infinity`, independent of
   `r,b,k`, and a certified radius
   `rho(r,b,k) >= (r b k)^(-C_L)`;
5. for every `x_0` in
   `T_rho={x: pi(x) in M_0, ||z(x)||_*<=rho}`, all iterates are defined,
   stay in `T_rho`, and have all three actual sequential Gram minima bounded
   below by explicit inverse polynomials;
6. either
   `||z(Phi(x))||_* <= A_L (r b k)^(C_L) ||z(x)||_*^2`
   or a linear contraction with a certified inverse-polynomial gap;
7. a tangential-increment bound summable along every trajectory, convergence
   to some `x_infinity in M_0`, and
   `||T_r-F(Phi^t(x_0))||_F/||T_r||_F >= 1/3` for every `t>=0`.

Every chart, projection, inverse-Gram, derivative, remainder, drift, and
objective constant must be displayed and polynomial in `r,b,k` for fixed
`L`. A qualitative neighborhood or an exponentially small radius fails.

## 3. Patch-closure quantifier gate

The theorem above contains a design-level obstruction that cannot be hidden.
The explicit graph retraction in the accompanying specification is
noncircular, but its projected point can drift by a second-order tangential
amount. A bounded local patch has a boundary, so a uniform-radius tube over
*all* of that patch is not forward invariant merely because the total drift
is summable: initial projected points may lie arbitrarily close to the patch
boundary.

A legal theorem therefore needs one of the following certificates before any
remainder work is allocation-relevant:

- an explicit invariant/asymptotic-phase retraction satisfying
  `pi(Phi(x))=pi(x)` on the tube, constructed without defining `pi` from the
  future orbit limit; or
- a boundaryless fixed-manifold patch with uniform polynomial chart and Gram
  bounds; or
- an exact inward/barrier inequality valid at every patch boundary point.

The usual inner-patch/outer-patch repair is not the frozen theorem: it would
start trajectories in a smaller tube and preserve only a larger one. A
tapered tube is also not the required uniform `T_rho`. None of the three legal
certificates is present in K1/K1-R1, and obtaining the first would itself be a
new invariant-foliation obligation.

## 4. Positive and negative certificates

**Positive certificate:** all seven theorem items plus the patch-closure gate,
with exact or certified inequalities and terminal 6 wording only.

**Negative certificate:** an exact/certified escape, nonsummable first-order
drift, inevitable Gram-boundary hit, super-polynomial projection/remainder
constant, or failure of constant objective separation within every candidate
inverse-polynomial tube.

Search non-hit, continuity, base-point spectrum, a single-sweep decrease, or
an unspecified stable-manifold theorem is neither certificate.

## 5. Target verdict at design stage

The mathematical endpoint is precise and falsifiable, but the patch-closure
quantifier is not legally instantiated by the currently explicit retraction.
This is a fatal design/allocation issue, not a theorem result and not a proof
of instability.

