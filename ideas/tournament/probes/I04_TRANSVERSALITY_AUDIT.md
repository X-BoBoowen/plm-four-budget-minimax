# G07-I04 Occupancy-Transversality Audit

## 1. Terminal Verdict

**Status: `KILL`.**

Two independent preregistered fatal gates are established:

1. the frozen `kappa_*(r)` gives zero on a flat, harmless optimal face even when
   regret is identically zero, so it is not a necessity-side characterization;
2. it depends only on the data span and is unchanged by arbitrary rescaling of
   covariance in tangent directions. The anchor comparator coefficient can stay
   constant while this local covariance scale changes, so the proposed
   statistical term lacks a required local norm.

Repairing the first defect requires quotienting out the optimal face or changing
the displacement set. Repairing the second requires a covariance-weighted local
parameter. Either change materially alters the frozen object and cannot rescue
G07-I04 under the same ID.

## 2. Definition and Exactness Discipline

The frozen object is

`kappa_*(r) = inf_{m in M_phi: 0<||m-m*||<=r}
              ||Pi_{S_D}(m-m*)||/||m-m*||`.

For a finite MDP, randomized Markov policies generate an occupancy polytope: the
convex hull of deterministic-policy occupancy vectors. That fact does **not**
make the displayed nonlinear ratio attain its minimum at a vertex. No such
general vertex claim is used here.

Each example below is chosen so the local feasible displacement set is an
explicit one- or two-generator cone. The ratio is then minimized analytically
for all sufficiently small `r`; these are **EXACT SYMBOLIC RESULTS**. A single
Bernoulli information calculation in Class 5 is a **CERTIFIED RATIONAL BOUND**
when its parameters are rational. No grid, floating-point result, or unproved
policy enumeration is reported as exact.

## 3. Class 1 — Full Local Coverage

### MDP and geometry

Take an `H=1`, `d=2` bandit with action-feature polytope
`M_phi=conv{m*,m*+u,m*+v}`, where `u,v` are orthonormal. Choose a linear reward
whose exposed optimum is `m*`. Let the data covariance have full range
`S_D=span{u,v}` and bounded eigenvalues.

For every nonzero displacement `d` from `m*`, `Pi_{S_D}d=d`. Hence, for every
radius inside the local polytope,

`kappa_*(r)=1`.

### Audit fields

| Field | Exact finding |
|---|---|
| Finite reduction | Not needed; the projection is identity on the entire continuous polytope. |
| `r -> 0` status | Exact constant limit 1. |
| Data span | Full `R^2`. |
| Covariance scale | Separately assumed bounded in this class. |
| Anchor mean coverage | Finite for `m*`; not equivalent to `kappa=1`. |
| Regime separated | Confirms the intended easy/full-local-coverage endpoint only. |

This class is a sanity check, not evidence that positive `kappa` is sufficient
under weak covariance or unknown occupancy geometry.

## 4. Class 2 — Anchor-Lower-Like Null Geometry

### MDP and geometry

Take an `H=1`, `d=2` bandit with

`M_phi={v+t u: 0<=t<=1}`, `S_D=span(v)`,

where `u` and `v` are orthonormal. The reward normal `-u` exposes
`m*=v` as the unique optimum, and the data sample only the `v` direction. The
local displacement is `d=t u`, so

`||Pi_{S_D}d||/||d||=0` and `kappa_*(r)=0`

for every `0<r<=1`.

### Audit fields

| Field | Exact finding |
|---|---|
| Finite reduction | The occupancy body is one line segment; every nonzero displacement has the same ratio. |
| `r -> 0` status | Exact constant limit 0. |
| Data span | Misses the unique local policy direction. |
| Covariance scale | Irrelevant after the direction is absent. |
| Anchor mean coverage | `m*=v` is covered although the tangent is not. |
| Regime separated | Reproduces the intended data-null tangent geometry. |

This is consistent with the proposed intuition but does not establish a
square-root lower bound; `H=1` has no positive-IBE sequential mechanism.

## 5. Class 3 — Mean-Cancelled Conditional Geometry

### MDP and geometry

Take `H=2` with two stage-2 contexts `c=+/-` reached with probability `1/2`.
The optimal action has zero feature in each context. Switching in context `+`
changes the feature by `u+v`; switching in context `-` changes it by `-u+v`.
Let `q_+,q_- in [0,1]` be the switching probabilities. The stage-2 occupancy
displacement is

`d(q_+,q_-)=((q_+-q_-)/2)u+((q_++q_-)/2)v`.

Use a reward normal `-v`, so the zero-switch policy is the unique optimum. Let
the data span be `S_D=span(v)`; a separate suboptimal data action with feature
`v` makes this span explicit.

Write `x=(q_+-q_-)/2` and `y=(q_++q_-)/2`. Feasibility gives `y>=|x|>=0`, and

`||Pi_{S_D}d||/||d|| = y/sqrt(x^2+y^2) >= 1/sqrt(2)`.

Equality holds when only one context switches. Therefore

`kappa_*(r)=1/sqrt(2)`

for every sufficiently small positive `r`. Equal switching
`q_+=q_-` cancels the hidden `u` coordinate and has ratio 1.

### Audit fields

| Field | Exact finding |
|---|---|
| Finite reduction | Analytic minimization over the two-generator cone; no vertex assertion. |
| `r -> 0` status | Exact constant limit `1/sqrt(2)`. |
| Data span | Contains only the aggregate `v` direction. |
| Covariance scale | Not encoded by the ratio. |
| Anchor mean coverage | The optimal mean is covered; conditional switch signs are not observed. |
| Regime separated | Shows positive angle can coexist with hidden conditional policy structure. |

This example is not a square-root-hard MDP. It is a geometry counterwarning:
the occupancy **mean** can have positive transversality while compressing away
which context changed. Projection angle alone does not certify conditional
decision identifiability.

## 6. Class 4 — Flat Optimal Face with Harmless Ties

### MDP and geometry

Take an `H=1`, `d=2` bandit with two actions having features `v` and `v+u`, data
span `S_D=span(v)`, and zero reward parameter. Every randomized policy is
globally optimal; the optimal face is the entire segment

`M_phi={v+t u:0<=t<=1}`.

Choose the covered optimum `m*=v`. For every `0<t<=r`, the displacement `tu` is
data-null, so

`kappa_*(r)=0` for all `0<r<=1`.

Nevertheless, every policy has exactly the same value and minimax regret is zero
for every sample size. The instance is linear-easy in the strongest possible
sense.

### Audit fields

| Field | Exact finding |
|---|---|
| Finite reduction | One line segment; exact for its continuum. |
| `r -> 0` status | Exact constant limit 0. |
| Data span | Misses motion inside the optimal face. |
| Covariance scale | Cannot matter because objective loss is identically zero. |
| Anchor mean coverage | `m*=v` is covered with constant coefficient. |
| Regime separated | `kappa=0` does not distinguish harmless ties from hardness. |

### Fatal implication

The frozen formula takes an infimum over policies reachable from the optimal
face but does not quotient out value-flat motion. Its stated “best-covered
optimal mean” convention does not remove displacements to other tied optima.
Thus zero `kappa` is not necessary for square-root hardness and does not even
imply positive regret sensitivity. This triggers the frozen necessity fatal
gate.

## 7. Class 5 — Positive Transversality with Incomplete/Ill-Scaled Covariance

### MDP and geometry

Take an `H=1`, `d=2` bandit with features

`m_0=0`, `m_D=delta u`, `m_1=u+v`,

where `0<delta<=1` and `u,v` are orthonormal. Choose reward normal `-(u+v)` so
`m_0` is the unique optimum. The data sample only action `m_D`, giving

`S_D=span(u)`, `Sigma=n delta^2 uu^T`, and `C_{D,pi*}=0`.

The local tangent cone at `m_0` is generated by `delta u` and `u+v`. Any
nonzero displacement has the form

`d=(a delta+b)u+bv`, with `a,b>=0`.

Since `a delta+b>=b`,

`||Pi_{S_D}d||/||d||
 =(a delta+b)/sqrt((a delta+b)^2+b^2) >=1/sqrt(2)`,

with equality at `a=0`. Therefore

`kappa_*(r)=1/sqrt(2)`

for all sufficiently small `r`, independently of `delta`. Yet the only nonzero
covariance eigenvalue is `n delta^2`, which can be arbitrarily small, while the
comparator coverage coefficient remains zero.

### Certified statistical-scale extension

Embed the same stage-1 features in an `H=2` MDP whose terminal Bernoulli mean is
linear in stage-1 features. Two coefficient values separated by `eta` in the
`u` direction change the sampled action's Bernoulli mean by `delta eta`. For
rational parameters bounded away from probabilities 0 and 1, the `n`-sample KL
divergence is at most a universal constant times

`n delta^2 eta^2`.

This is a **CERTIFIED RATIONAL BOUND** from the Bernoulli KL inequality. Thus a
confidence interval for the `u` coefficient has scale at least
`1/(delta sqrt(n))`, although `S_D`, `kappa_*(r)`, and the comparator coefficient
above are unchanged. This statement certifies missing local statistical scale;
it is not presented as a complete regret lower bound.

### Audit fields

| Field | Exact/certified finding |
|---|---|
| Finite reduction | Analytic minimization over a two-generator cone. |
| `r -> 0` status | Exact constant `1/sqrt(2)`. |
| Data span | Fixed `span(u)` for every `delta>0`. |
| Covariance scale | Eigenvalue `n delta^2`, arbitrarily small. |
| Anchor mean coverage | `C=0` for the zero-mean optimum, independent of `delta`. |
| Regime separated | Same span angle and comparator coverage, different tangent-direction estimation scale. |

### Fatal implication

`kappa_*(r)` cannot handle covariance scale. The theorem's `sqrt(d/n)/kappa`
term and comparator-only `C` do not encode the inverse-covariance norm of local
projected displacements. A statistically meaningful repair must replace the
Euclidean span projection by a covariance-weighted local modulus or add a local
eigenvalue/width parameter. That is a different controlling object.

## 8. Five-Class Summary

| Class | `kappa_*(r)` near zero | Data-span finding | Covariance finding | Robustness implication |
|---|---:|---|---|---|
| Full local coverage | 1 | complete | well scaled by construction | intended easy endpoint only |
| Anchor-lower-like | 0 | null tangent | scale irrelevant | intended hard geometry, no lower proof |
| Mean-cancelled | `1/sqrt(2)` | aggregate direction observed, conditional sign hidden | omitted | positive angle does not give conditional identifiability |
| Flat harmless face | 0 | flat motion unobserved | irrelevant | zero regret; fatal necessity counterexample |
| Positive/incomplete covariance | `1/sqrt(2)` | fixed for all `delta>0` | eigenvalue `n delta^2` | angle omits local statistical scale |

## 9. Comparison with Neighboring Quantities

### Anchor `C_{D,pi}`

`C` measures the inverse-covariance norm of one comparator mean, stage by stage.
`kappa` measures Euclidean angles of nearby mean displacements. Neither implies
the other: Class 2 has covered `m*` but `kappa=0`; Class 5 has `C=0` and positive
`kappa` while tangent covariance scale degenerates.

### Feature covariance coverage

The support/range of covariance determines `S_D`, but eigenvalues do not affect
`kappa`. Class 5 keeps the range and angle fixed while changing the eigenvalue by
an arbitrary factor. Therefore `kappa` is not a standard condition number; it is
strictly less informative statistically.

### Density-ratio concentrability

Density ratios compare state-action occupancies with data probabilities. An
unsampled action has infinite density ratio even if its **feature displacement**
projects positively into `S_D`; Class 5 exhibits this separation. Conversely,
full density support can have poor feature conditioning. There is no bidirectional
implication without extra feature/distribution assumptions.

### Metric regularity and error bounds

For the explicit polyhedral cones, a positive projection angle is a familiar
linear-regularity/error-bound constant for the pair “tangent cone versus data
nullspace.” That geometric interpretation is natural and noncircular. But
metric regularity of a set intersection does not by itself provide a statistical
norm, identify the unknown transition-dependent occupancy body, or remove
value-flat directions. I04 therefore imports only the angle, not a complete
learnability characterization.

### Neu–Okolo feature occupancy

Neu–Okolo optimize in feature-occupancy space under a linearly realizable reward
and transition model. Their primary result explicitly uses empirical covariance
coverage of a direction and supplies an efficient algorithm without an occupancy
oracle. I04 differs in using a local angle and the anchor low-IBE model, but its
claim is not strengthened by that difference: the five-class audit shows the
angle omits the covariance scale that their guarantee retains.

## 10. Observability and Oracle Audit

`M_phi(M)` depends on transition laws for all policies, including unsampled
state-action pairs. The frozen learner receives only tuples and no model,
simulator, optimal occupancy, or occupancy-optimization oracle. The card's
information-theoretic “robust optimization over feasible occupancy means” is
not an algorithm description unless it constructs a data-defined outer set and
proves validity under low IBE.

Treating the true occupancy polytope, its optimal face, or a linear-optimization
oracle over it as input would violate the frozen information model. The card
acknowledges this but supplies no oracle-free route. This is an additional park/
kill pressure; it is not needed for the terminal decision because Classes 4 and
5 already fire fatal gates.

## 11. Necessity and Sufficiency Attacks

- **Zero `kappa`, linear-easy:** established exactly by Class 4. Necessity fails.
- **Positive `kappa`, square-root-hard:** not established. Class 3 shows lost
  conditional identity; Class 5 shows missing statistical scale, but neither is
  claimed as a complete anchor-baseline square-root lower family.
- **Positive `kappa` sufficient for linear robustness:** unsupported after the
  covariance-scale audit; the proposed parameter cannot state the required local
  confidence width.
- **One-way sufficient condition:** even if a covariance-repaired positive-angle
  upper survived, the frozen necessity direction is already false. The remaining
  result would be a one-way local-coverage condition, which is itself a frozen
  kill condition.

## 12. Collision and Reviewer Audit

- **Closest theorem/object:** polyhedral metric regularity for the angle;
  Neu–Okolo for feature-occupancy optimization with covariance-direction
  coverage; the anchor for comparator mean coverage.
- **Exact difference:** local contact with the data span under low IBE.
- **Is the difference material?** Geometrically yes, statistically incomplete.
- **Strongest Reviewer 2 attack:** “The formula counts harmless motion inside an
  optimal face as degeneracy and discards eigenvalue scale; after repairs it is a
  covariance-weighted local coverage condition plus an occupancy oracle.”
- **Structure required for ICLR:** a tie-quotiented, covariance-weighted,
  observable modulus with both upper and lower theorems. That is not G07-I04's
  frozen object.
- **Distance to minimum bar:** fatal theorem-identity repair, not scoreable.

## 13. Exactness/Computation Confirmation

No continuous occupancy optimization was called exact by virtue of rational
coordinates. No `r -> 0` value came from a grid. Each exact value is constant on
an analytically described cone for all sufficiently small radii. No program was
needed, and no solver non-result was interpreted mathematically.
