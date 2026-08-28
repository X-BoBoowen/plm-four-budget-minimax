# CRITADAM-F0 Common Native Interface

**Status:** frozen-protocol instantiation for formulation comparison; not a
theorem, proof, probe, or novelty claim.  
**Evidence boundary:** C0-local sources only; F0 external-search budget is
zero.

## 1. Critical objective class

For `d>=1` and `L0,L2,Delta>=0`, let

```text
F2(L0,L2,Delta)
```

contain every pair `(f,x1)` satisfying:

1. `f:R^d->R` is finite and `C^1`, hence continuous and closed; it is proper
   and `f_*:=inf_x f(x)>-infinity`;
2. `grad f` is locally absolutely continuous on every line segment;
3. its classical Hessian therefore exists almost everywhere and obeys,
   globally almost everywhere,
   `||Hf(x)||_op <= L0+L2||grad f(x)||_2^2`;
4. `f(x1)-f_*<=Delta`.

The linewise absolute-continuity clause is the minimum interface used here to
make an a.e. Hessian inequality operational along an optimization segment. A
bare `C^1` function with an a.e. Hessian but no fundamental theorem for its
gradient would be too weak for the intended calculus. Requiring `C^2`
everywhere would be cleaner but unnecessarily delete the source class's a.e.
formulation.

`Delta` is an externally supplied valid upper bound. Neither the learner nor
the theorem is given the numerical value of `f_*`.

## 2. Units and vertical scaling

With objective unit `[F]` and parameter-space unit `[X]`:

| Quantity | Unit |
|---|---|
| `f,Delta` | `[F]` |
| `grad f,epsilon,sigma,lambda` | `[F]/[X]` |
| `Hf,L0` | `[F]/[X]^2` |
| `L2` | `1/[F]` |
| `eta` | `[X]` |
| `kappa=L2 Delta` | dimensionless |

For `f_c=cf`, `c>0`, the same `(x1,d)` belongs to

```text
F2(cL0,L2/c,cDelta),
```

and accuracy/noise/stabilizer scale as

```text
(epsilon,sigma,lambda) -> (c epsilon,c sigma,c lambda).
```

Thus `kappa=L2Delta` is invariant. An Adam update is trajectory-equivariant
under this vertical scaling when `eta,beta1,beta2` are unchanged and
`lambda` is multiplied by `c`: both bias-corrected moments scale by `c` and
`c^2`, so the normalized direction is unchanged.

## 3. Nonemptiness and naturalness audit

- The class is nonempty: constants, quadratics, and every globally
  `L0`-smooth lower-bounded objective lie in the `L2=0` face and hence in
  `F2`.
- These examples do **not** certify a genuinely quadratic-growth regime;
  they also satisfy stronger subcritical assumptions.
- C0 verified that logarithmic/self-concordant examples motivate the critical
  exponent. The canonical natural examples generally live on a proper open
  domain with barrier behavior. The frozen F0 full-domain interface excludes
  such examples unless an everywhere-finite reparameterization preserves the
  exact Hessian-gradient inequality.
- Within the zero-search evidence set, no native ML loss on all of `R^d` was
  verified to require quadratic gradient growth rather than an `L0+Lq|g|^q`,
  `q<2`, bound. This is an explicit paper-floor risk, not a proof that no such
  loss exists.
- A nearby but out-of-class statistical example is the one-parameter
  positive-domain likelihood/barrier `f(x)=a x-log x`, `x>0`: its curvature
  is a quadratic function of its gradient up to constants, but its domain is
  not `R`. It cannot be used as an F0 witness without changing the frozen
  interface.

Accordingly, every card must mark its natural-ML witness as unverified under
the actual common class; ordinary smooth witnesses receive no critical credit.

## 4. Native Adam recursion

For `t>=1`, conventional decay parameters satisfy `0<=beta1,beta2<1`:

```text
m0=0, v0=0, x1 supplied,
gt = oracle(xt),
mt=beta1 mt-1+(1-beta1)gt,
vt=beta2 vt-1+(1-beta2)gt^2,
mhat_t=mt/(1-beta1^t),
vhat_t=vt/(1-beta2^t),
x_{t+1}=x_t-eta_t mhat_t/(sqrt(vhat_t)+lambda_t).
```

All second-moment operations are coordinatewise. `lambda_t>0` is mandatory;
`lambda_t=0` can produce `0/0` in a zero-gradient coordinate. A card calling
this algorithm “Adam” must use `beta1>0` and `beta2>0`; `beta1=0` is recorded
as a RMSProp-like boundary check, not the main optimizer.

Two oracle modes are available but never mixed in one theorem:

- `D`: `gt=grad f(xt)` exactly;
- `S(sigma)`: conditional unbiasedness and
  `||gt-grad f(xt)||_2<=sigma` almost surely.

## 5. Parameter information and causality

A card selects known quantities from
`d,L0,L2,Delta,epsilon,delta,sigma,T`. It may use a fixed rule, a schedule
precommitted from a declared horizon, or a causal rule measurable with respect
to past iterates and gradients.

The following are unavailable in every card:

- the value of `f_*`;
- a realized/future trajectory gradient supremum;
- a basin or invariant region not supplied by native data;
- future gradients or random samples;
- a hidden line-search, Hessian, projection, or feasibility oracle;
- post-hoc choice among parameter trajectories.

An existence statement for parameters is legal only if the rule is explicitly
computable from the declared known inputs. No card may introduce `G` as an
input or use a formula containing `1/(2-rho)`.

## 6. Metrics and complexity

- Deterministic target:
  `min_{1<=t<=T}||grad f(xt)||_2<=epsilon`.
- Stochastic target, if selected: the card must choose either a high-
  probability or expectation statement and name the exact average/minimum
  metric.
- Query complexity is `T`, one first-order oracle call per iteration. No
  runtime claim is included.
- A scale-free fixed-accuracy comparison may set
  `epsilon_theta=theta sqrt(L0 Delta)` for `L0Delta>0` and fixed
  `theta in (0,1)`. This quantity has gradient units and scales by `c` under
  `f->cf`.

## 7. Degenerate faces

- `Delta=0`: differentiability and global optimality of `x1` imply
  `grad f(x1)=0`; stationarity at `T=1` is trivial and carries no paper value.
- `L2=0`: ordinary global smoothness; any result obtained only on this face is
  not critical-generalized-smoothness theory.
- `L0=0`: formulas using `epsilon/L0` are illegal. Cards restrict their
  nontrivial claims to `L0>0` and record the face separately rather than
  silently divide by zero.
- `d=1`: fully included. A lower branch may use it, but must isolate critical
  curvature rather than replay a generic Adam divergence.
- `sigma=0`: exactly oracle mode `D`; stochastic formulas containing both
  `sigma` and `1/sigma` do not define this limit.
- `lambda->0`: only a limit outside the stated algorithm. Every finite run
  uses strictly positive `lambda`.

## 8. Interface verdict

The native class, algorithm, information set, stationarity metric, and scaling
map are mathematically well-defined. Its unresolved defect is scientific, not
syntactic: the current verified evidence supplies no genuinely critical,
everywhere-finite native ML witness on `R^d`. That defect is carried unchanged
into all three frozen cards and is tested at G5.
