# TB1-S01-C0 Assumption-Inclusion Audit

## 1. Frozen class

Let `A2(L0,L2)` denote differentiable, closed, lower-bounded functions on an
open Euclidean domain whose Hessian exists almost everywhere and satisfies

```text
||H f(x)||_op <= L0 + L2 ||grad f(x)||_2^2.
```

This section compares objective assumptions only.  A theorem collision still
requires algorithm, oracle, parameter information, probability, and
conclusion inclusion.

## 2. Power-family inclusions

For every `0<=q<2` and constants `a,b,c>0`, Young/power absorption gives a
finite constant `K` such that

```text
a + b u^q <= K + c u^2  for all u>=0.
```

Therefore, under matched differentiability/norm/domain quantifiers, every
global `q<2` Hessian-growth class is contained in some `A2` class.  The
converse fails: the NeurIPS 2023 generalized-smoothness source identifies
logarithmic/self-concordant critical functions with genuinely quadratic
gradient growth, which need not admit an affine or `q<2` global bound.

Consequences:

- Hong--Lin's `q<2` class, Yang et al.'s `alpha<=1` class, and ordinary
  `(L0,L1)` Hessian classes are **strictly stronger objective assumptions**
  than the full frozen critical class after compatible regularity is imposed.
- A positive theorem on one of those smaller classes does not cover `A2`.
- This direction is structural; it does not rely on a newly constructed
  critical Adam counterexample.

## 3. Coordinatewise and norm-smooth classes

### Zhang--Zhou--Zou

Their rowwise first-order bound implies, at differentiability points, a row
bound on the Hessian.  Summing rows gives a Euclidean operator/Frobenius bound
of the form

```text
||H f(x)||_op <= C_d(L0 + L1||grad f(x)||_2),
```

which is absorbed into `A2` with dimension-dependent constants.  Hence their
smoothness assumption is smaller/stronger, not a cover of `A2`.  Conversely,
`A2` permits quadratic growth and does not give their coordinatewise affine
bound.

### Xie--Mohamadi--Li

Constant `ell_infinity` smoothness implies a bounded Hessian in the associated
induced norm and, by finite-dimensional norm equivalence, Euclidean standard
smoothness with dimension constants.  This is again a subset of `A2` (take
`L2=0` after conversion).  `A2` does not imply a global constant Hessian bound
in any fixed equivalent norm.  Thus their theorem is strictly stronger in
objective geometry and also changes the stationarity norm.

## 4. Exact critical GD source

Li--Qian--Tian--Rakhlin--Jadbabaie Definition 1/Definition 3 uses the same
almost-everywhere Euclidean Hessian formula and the same closed-open-domain /
lower-bound conditions.  At `rho=2`, its objective class is **equivalent** to
`A2` up to notation.

Theorem 5.4 nevertheless does not imply an Adam result.  Constant-step GD is
not source Adam, its deterministic lower-bound conclusion is not the source
high-probability average-stationarity conclusion, and no reduction transfers
the hard GD orbit to Adam's coordinatewise normalization and momentum.

## 5. Incomparable formulations

### Anisotropic relative smoothness (Oikonomidis et al.)

- `A2` does not imply relative anisotropic smoothness for an arbitrarily fixed
  reference kernel: the Euclidean scalar growth bound supplies no comparison
  with that kernel's dual Hessian/translation geometry.
- Relative anisotropic smoothness does not imply `A2`: a reference kernel can
  absorb curvature growth not bounded by a quadratic function of the
  Euclidean gradient.

The assumptions are **incomparable**, and their optimizer only matches
zero-memory Adam in a special example.

### Function-value curvature plus Łojasiewicz geometry (Vaswani et al.)

- `A2` does not imply `||H||<=H0+H1 f` plus a uniform Łojasiewicz inequality.
  At the critical exponent, the reverse generalized-PL inequality cannot be
  globally solved for `||grad f||` once the function gap exceeds its critical
  ceiling; lower boundedness alone also gives no gradient domination.
- Function-value curvature plus Łojasiewicz geometry does not by definition
  imply the exact global `L0+L2||grad f||^2` Hessian formula on every point;
  the controls are in a different state variable and add a separate
  error-bound condition.

Thus the theorem assumptions are **incomparable** as native classes.  Any
overlap is conditional and strictly more structured than frozen TB1-S01.

## 6. Algorithm/noise inclusion failures

Even where an objective class is a subset of `A2`, theorem inclusion fails:

- random reshuffling is not the source conditionally unbiased online oracle;
- a scalar second moment is not the source coordinatewise `v_t`;
- no bias correction / positive `v0` is not a notation-only reindexing of
  zero-initialized bias-corrected Adam;
- deterministic theorems do not imply the stated bounded-noise
  high-probability guarantee;
- expectation bounds do not imply a `1-delta` simultaneous trajectory cap;
- SignGD/RMSProp/AN-GD/nonlinear-preconditioned GD are different optimizers;
- a global Łojasiewicz or PL condition is an additional structural
  assumption, not a parameter map.

## 7. Boundary legality

The inclusion audit separates two conclusions:

1. **Class legality — YES.** `A2` is nonempty and natural.  The exact critical
   GD source gives logarithmic and self-concordant examples and a Theorem-5.4
   hard family.
2. **Frozen theorem legality — NO.** Theorem 4.1 requires
   `(C_1 Delta_1 L_2)^(1/(2-2))`, which is not a real-valued condition.
   Choosing a limiting convention is not canonical: bases below, equal to,
   and above one behave differently, and Lemma E.5 reveals the corresponding
   small-gap threshold.

The second conclusion controls the C0 terminal.  A new statement such as
“there exist parameters depending on `L2,Delta1`,” or one adding
`Delta1 L2<c`, would need a new ID and a fresh generation/collision audit.

