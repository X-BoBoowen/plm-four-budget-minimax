# PLANARSEL-K0 theorem-level collision matrix

Target fields: finite positive-mass distribution on `R^2`; selectable nodes
must be original support points; exactly three unweighted selections;
repetition allowed; squared error divided by the same distribution's total
variance; worst case over every finite support and mass vector.

| Lineage | Native input / access | Weights and repetition | Scale | Quantifiers / conclusion | Collision verdict |
|---|---|---|---|---|---|
| Hanneke et al. 2025 governing theorems | finite multiset or finitely supported distribution; support-sequence selector | unweighted, fixed `n`, repetition allowed | full-population squared-loss optimum/variance | exact `d=1`, `d=2,n=2`, general upper/lower; fixed higher-dimensional cells posed open | **Ancestor, not collision.** Proposition 2 directly supplies support `<=3` reduction and receives no new credit. |
| Tinarrage 2026 sharp approximate Caratheodory | a simplex in a known enclosing ball; target in its convex hull | denominator-`k` barycenters, repetitions allowed in the main theorem | enclosing-ball radius | sharp maximum Euclidean covering radius over simplex geometry and target | **Closest near-collision.** For a unit-ball planar triangle and `k=3` it gives absolute radius `1/3`; it neither divides by `tr(GM(p))` nor yields the target-dependent `1/5` ratio. |
| Maurey / Mirrokni / Reis--Rothvoss / Combettes--Pokutta | point in a convex hull plus a norm/linear oracle | sampled averages or sparse convex combinations; optimized weights occur in algorithmic versions | diameter, outer radius, Banach norm | asymptotic/dimension-free cardinality-error bounds | **No direct collision.** Constants and native scale differ; they do not solve a fixed planar cell. |
| Steinitz / colorful Steinitz | bounded zero-sum vector sequence(s) | permutation and partial sums, not repeated support choice around an arbitrary mass vector | max vector norm | discrepancy bounds uniform in sequence length | **No direct collision.** No target covariance normalization or denominator-three grid. |
| Integer Caratheodory | integer point in a dilation of a special integral polyhedron | exact integer decomposition with multiplicities | lattice/polyhedral | TU, (poly)matroid, and projection classes | **No direct collision.** Arbitrary real triangles and approximate metric error are outside the theorem. |
| Chevallier empirical quantization | probability measure in a metric space | equal weights; representative locations may be freely chosen | Wasserstein/quantization error | rates for best uniform empirical approximation | **No direct collision.** Original-support restriction and mean-only objective are absent. |
| Peled Chebyshev-type quadrature | measure on an interval/domain; moments are supplied | equal node weights; new nodes allowed | moment matching | existence for sufficiently many nodes and prescribed moment degree | **No direct collision.** Exact moment matching uses a different selectable set and node-budget regime. |
| Maalouf--Jubran--Feldman exact coreset | finite vectors/matrix rows | arbitrary positive coreset weights | exact mean/covariance | fast weighted support compression | **No direct collision.** Allowing weights removes the denominator-three obstruction. |
| Chauvet--Ruiz-Gazen pivotal sampling | finite population values and inclusion probabilities | random without-replacement sampling; unbiased totals | design variance | variance domination relative to with-replacement designs | **Adjacent, not collision.** PLANARSEL certificate need not be unbiased and concludes existence of one deterministic repeated multiset. |
| Barak-Pelleg--Berend 2026 super-teaching | i.i.d. sample, known target/distribution and local density | subset without repetition | probabilistic estimation error | high-probability asymptotic best-subset rates | **Forward but non-equivalent.** Random-sample asymptotics do not bound the deterministic worst-case finite-population ratio. |

## Strongest reparameterization attacks

1. **Tinarrage radius to variance.**  A triangle in its smallest enclosing
   ball has a radius bound, but its target variance can tend to zero as mass
   concentrates at one vertex.  There is no uniform conversion of the sharp
   radius constant into `V/5`.  The PLANARSEL proof instead constructs a
   target-mass-dependent second-moment certificate.
2. **Weighted Caratheodory to unweighted selection.**  Exact weighted mean
   preservation does not force weights to be multiples of `1/3`; rounding the
   weights is precisely the nonstandard obligation.
3. **Unbiased sampling variance to deterministic existence.**  Ordinary
   multinomial sampling gives `E||q-p||_G^2=V/3`, not `V/5`.  The new
   certificate improves the constant only by permitting a target-dependent
   biased distribution over empirical measures; pivotal-sampling theorems do
   not state this identity.
4. **Quadrature to support selection.**  Equal-weight quadrature may invent
   nodes.  Restricting nodes back to the original finite support invalidates
   the existence theorem.

## Decision

`NO DIRECT THEOREM COLLISION FOUND THROUGH 2026-08-12; NO NOVELTY CREDIT
CLAIMED.`  The result is not Terminal D.  Its paper-level status is decided
separately by the frozen reusable-structure and ICLR gates.
