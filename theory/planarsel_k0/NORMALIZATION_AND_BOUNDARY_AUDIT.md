# Normalization and boundary audit

## 1. Squared-loss identity

For every `h`, expand `h-X=(h-mu_P)+(mu_P-X)`.  The cross term has
expectation
`2<h-mu_P,E(mu_P-X)>=0`.  Hence

```math
\mathbb E\|h-X\|^2=\|h-\mu_P\|^2+V_P.
```

This proves the `F=1+sup R` relation whenever `V_P>0`.

## 2. Degenerate variance

For a finitely supported positive-mass distribution, `V_P=0` iff every
support point equals `mu_P`, so the support is a singleton.  Every selected
average then equals the mean.  Following the source convention, the loss
ratio is defined to be one.  Such measures do not affect `sup R`, whose
domain explicitly requires `V_P>0`.

## 3. Euclidean invariances

For a similarity `T(x)=aUx+b`, where `a!=0` and `U` is orthogonal,

```math
\mu_{T_\#P}=aU\mu_P+b,\quad
V_{T_\#P}=a^2V_P,\quad
\delta_n(TS,T\mu)=a^2\delta_n(S,\mu).
```

Thus `R_n` is invariant under translation, nonzero scaling, reflection, and
rotation.  A general nonsingular affine map is not an invariance: it changes
the Euclidean quadratic form anisotropically.  We may set `mu=0` and `V=1`,
or fix an edge frame and retain its full positive-semidefinite Gram matrix;
we may not turn an arbitrary triangle into an equilateral one for free.

## 4. Multisets, rational measures, and irrational measures

A finite multiset induces a rational probability measure.  Conversely every
rational finitely supported measure becomes a multiset after multiplying by
a common denominator.  For a fixed set of distinct support locations with
all masses bounded away from zero, `mu_P`, `V_P`, and the finite minimum
`delta_n` are continuous in the masses.  Therefore irrational positive
masses are approximable by rational positive masses without changing the
support, and their ratios are limits of multiset ratios when `V_P>0`.

This is not uniform at the boundary of the probability simplex.  When a mass
tends to zero, the limiting distribution drops an atom, while every
pre-limit selector may still choose that atom.  Consequently the selector's
finite feasible set changes discontinuously at zero mass.  Density justifies
the supremum equality, not attainment or naive boundary substitution.

## 5. Repetition

For `S={s_1,...,s_m}`, the complete feasible set is

```math
S^{(n)}_{\rm eq}=\left\{n^{-1}\sum_{i=1}^m k_is_i:
k_i\in\mathbb Z_{\ge0},\ \sum_i k_i=n\right\}.
```

It is finite, includes repetitions, and has `binomial(n+m-1,m-1)` count
vectors before geometric coincidences.  All exact enumerations use this set.
Without repetition, the source problem and all constants change.

## 6. Escape, rare atoms, and attainment

The similarity normalization `mu=0,V=1` bounds only the mass-weighted second
moment.  An atom of mass `epsilon` may have norm of order
`epsilon^{-1/2}`; normalized supports are therefore not uniformly compact.
Nor is the number of atoms bounded a priori.  A direct compactness argument
over supports is invalid.

The source's convex-function reduction avoids both defects: for every finite
`P` it produces a same-mean `Q` on at most `d+1` existing atoms with
`V_Q<=V_P`, and the restricted selector can only have larger minimum error.
This is an inequality for each `P`, not an assumption that a supremum is
attained.  It legitimizes a finite-support-size reduction even for sequences
with rare atoms escaping to infinity.

After reduction in the plane, support positions still need not form a compact
set under `V=1`, because a reduced barycentric weight can approach zero.
Any claim based on maximizing a continuous function over a closed triangle
parameter box must separately include these boundary/collinear limits.

## 7. Admissibility under normalization

Similarity maps preserve finite support, distinctness of support locations,
strict positivity of masses, `V>0`, and the permitted sequence selections.
Deleting, merging, or assigning zero mass to an atom does not preserve the
admissible support and is used only as a separately justified limit or as the
output of the source reduction.

**Verdict.** Translation/rotation/scale normalization is exact.  General
affine normalization, unqualified compactness, and support-boundary
continuity are rejected.
