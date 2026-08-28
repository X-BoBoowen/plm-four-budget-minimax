# CRITADAM-F0 Scaling and Quantifier Audit

**Scope:** formulation-legality algebra only. No theorem, proof lemma,
counterexample, probe, or numerical experiment is produced.

## 1. Exact finite-cap algebra

The C0 source route requires

```text
G^2 >= 6Delta(3L0+4L2G^2).
```

Writing `kappa=L2Delta` gives

```text
(1-24kappa)G^2 >= 18Delta L0.                 (A)
```

For the nondegenerate case `Delta L0>0`, (A) has a finite positive solution
if and only if `kappa<1/24`; a minimal algebraic choice is

```text
G_A^2 = 18Delta L0/(1-24kappa).
```

At `Delta=0`, the initial point is already stationary. At `L0=0`, the right
side of (A) is zero: the inequality alone permits positive `G` for
`kappa<=1/24` and forbids it for `kappa>1/24`, but this does not settle the
other proof conditions.

## 2. Why `1/24` is not a scientific threshold

`1/24` is the coefficient produced by one C0 appendix comparison. It is only
the boundary at which that sufficient absorption inequality changes sign.
The earlier reverse-PL map has ceiling `1/(12L2)`, giving a different
constant, and neither calculation supplies an Adam lower bound above its
constant. Therefore:

- `kappa<1/24` is a source-proof sufficient regime candidate;
- `kappa=1/24` is not called critical or sharp;
- `kappa>1/24` means this cap argument fails, not Adam;
- no card may advertise `1/24` as the algorithmic phase transition.

## 3. Scale covariance of the cap

Under `f->cf`,

```text
Delta' L0' = c^2 Delta L0,
kappa'=kappa,
G_A'=c G_A.
```

Thus (A) and its explicit cap have correct gradient scaling. The corresponding
effective source-local smoothness expression becomes

```text
L_A = 3L0+4L2G_A^2 = 3L0/(1-24kappa),
```

which scales as `cL_A`. An accuracy-scaled step `eta=a epsilon/L_A` has units
of `x` and is invariant as a trajectory length under vertical scaling; a
stabilizer `lambda=b epsilon` has the correct gradient scaling.

## 4. Known GD critical regime

C0 verified Li--Qian--Tian--Rakhlin--Jadbabaie Theorem 5.4 on the same
almost-everywhere Euclidean Hessian-growth class. For `kappa=L2Delta>=10`,
every constant-step GD choice has a constructed instance on which it either
does not reach `1`-stationarity or requires at least

```text
exp(kappa/8)/6
```

iterations. The deterministic first-order access matches F0 mode `D`, but the
optimizer is GD and the theorem is existential over a hard instance. Vertical
scaling carries its `1`-stationarity normalization to an arbitrary scaled
accuracy while preserving `kappa`.

This supplies no Adam lower or upper result. It leaves a large unclassified
constant interval between the source-proof candidate `kappa<1/24` and the GD
hard regime `kappa>=10`.

## 5. Quantifier templates

### Uniform upper

A legal upper has the order

```text
there exist universal constants and one explicit parameter rule R such that
for every d,L0,L2,Delta,epsilon in its declared nondegenerate regime,
for every (f,x1) in F2(L0,L2,Delta),
the R-generated Adam trajectory reaches the declared metric by T(...).
```

The rule precedes the objective and cannot depend on a realized cap.

### Algorithm-family lower

A legal lower has the order

```text
for every rule R in an explicitly bounded, nondegenerate native Adam family,
there exist d, parameters, and (f,x1) in the same objective class
such that R needs at least T_lower calls or fails the declared metric.
```

The family must exclude `eta=0`, unbounded stabilizers, and post-hoc rules,
but arbitrary exclusions create assumption risk and must be visible.

### Separation

A legal separation requires a uniform Adam upper and the already verified
existential GD lower on a common scale-orbit of the same objective class,
oracle, initial-gap parameter, and stationarity accuracy. Different optimizers
alone are not a complexity separation.

## 6. Edge and no-move checks

| Check | Legal interpretation |
|---|---|
| `L2->0` | Must reduce continuously to ordinary smooth complexity; no critical credit. |
| `Delta->0` | `T=1`; exclude from nontrivial rate claims. |
| `sigma=0` | Use deterministic mode directly; do not take an undefined stochastic formula limit. |
| `d=1` | Included; useful only if critical mechanism, not generic Adam pathology, is certified. |
| `beta1=0` | RMSProp-like boundary, not the main Adam claim. |
| `lambda->0` | Not an allowed finite-run parameter; `lambda>0` prevents coordinate `0/0`. |
| horizon tuning | Legal only when `T` is declared before observations and the schedule uses no future gradients. |

For upper cards, `eta>0` and the declared horizon must make cumulative nominal
movement nonvanishing: with the frozen candidate forms below,
`T eta` grows at least as `Delta/epsilon` in the nondegenerate regime. For
lower cards, the quantified family imposes both lower and upper scale-aware
bounds on `eta` and `lambda`; a witness cannot win only because the algorithm
was frozen at the start.

## 7. Audit verdict before gates

`kappa` is dimensionless and a legitimate organizing variable. The algebra
supports a small-`kappa` *proof regime* and the verified GD source supports a
large-`kappa` *GD-hard regime*. It does not establish an Adam threshold,
matching constants, or an Adam/GD separation. Any such claim remains an
aspirational card obligation.
