# PLANARSEL-K0 kernel protocol

## Freeze record

- Phase: `PLANARSEL-K0 — SHARP UNWEIGHTED DATA SELECTION FOR PLANAR MEAN
  ESTIMATION`.
- Definition time: `2026-08-12T18:35:00+08:00`.
- Status at freeze: source-derived theorem kernel; no active Idea or Program.
- Prior state: NORMGAP-K0 Terminal D accepted and closed at zero scientific
  credit; formal progress remains 12 percent until this kernel terminates.

## Exact object

Let `P` be a finitely supported probability distribution on `R^2`, with every
listed support point having strictly positive mass.  Put

\[
 \mu_P=\mathbb E_PX,\qquad
 V_P=\mathbb E_P\|X-\mu_P\|_2^2.
\]

For `V_P>0`,

\[
 R_n(P)=\frac{\min_{x_1,\ldots,x_n\in\operatorname{supp}(P)}
 \left\|n^{-1}\sum_{j=1}^n x_j-\mu_P\right\|_2^2}{V_P},
 \qquad F(2,n)=1+\sup_P R_n(P).
\]

The minimizing object is an ordered support sequence and repetitions are
allowed.  The audit must separately resolve `V_P=0`, finite multiset versus
finite-support distribution, irrational-mass approximation, attainment,
vanishing-mass support discontinuity, and small-mass atoms escaping to
infinity.

## Target hierarchy, in order

1. Exact matching characterization of `F(2,n)` for all `n>=2`.
2. A nonstandard structural theorem valid for every planar `n`, such as a
   genuine extremizer/support reduction or sharp geometric finite reduction.
3. Exact matching value of the first unknown cell `F(2,3)`.
4. Terminal B additionally requires a reusable nontrivial structural theorem
   and no direct theorem collision.
5. An isolated cell, numerical conjecture, symmetric-family optimum, or
   nonmatching improvement cannot by itself clear the paper floor.

No answer formula is frozen or presumed.

## Unique main route

`H1 — EXTREMAL-MEASURE REDUCTION PLUS PLANAR GEOMETRY`.

The route will:

1. prove the exact translation, nonzero-scale, and orthogonal invariances;
2. identify the numerator as the squared distance from `mu_P` to the `n`-fold
   equal-weight Minkowski average of the support;
3. test moment-problem, convex-geometric, Voronoi-cell, supporting-hyperplane,
   and extreme-measure reductions without silently replacing equal-weight
   support selection by convex-hull selection;
4. derive a global sharp upper bound only from a theorem covering every finite
   support distribution and all boundary sequences;
5. seek a matching exact construction;
6. explain any dimension dependence structurally.

Ordinary Caratheodory, approximate Caratheodory, or Maurey sampling receives
no extremizer-reduction credit unless it preserves support availability, mean,
second moment, and the minimum over repeated equal-weight sequences with the
correct quantifiers.

## Frozen lower-bound construction tournament

The following families are fixed before any new derivation or computation.

### L1 — two-point asymmetric family

Support `{a,b}` with mass `p` at `a` and `1-p` at `b`, reduced by invariance
to `{0,e_1}` with `p in (0,1)`.  The audit must enumerate the four possible
counts `k=0,1,2,3` in a three-selection, compute exact mean/variance and
`R_3`, and assess extension to general `n`.

### L2 — three-point noncollinear family

Support `{0,u,v}` with `det(u,v)!=0`, positive masses `(p,q,1-p-q)`.
Normalize the covariance trace and one orientation, but retain triangle shape
and masses.  The audit must enumerate count triples `(k_0,k_1,k_2)` summing to
three, compute the nearest empirical mean, and search exact rational/algebraic
subfamilies including but not limited to equilateral and isosceles shapes.

### L3 — four-or-more-point non-centrally-symmetric family

Primary frozen representative: support `{0,u,v,u+v}` with arbitrary positive
masses not constrained by opposite-pair equality and `det(u,v)!=0`.  The
finite falsifier may also use five- and six-point generic supports, but no new
named construction family may replace L3.  Count vectors summing to three,
mean, variance, and nearest empirical mean must be evaluated exactly for any
claimed witness.

Each family's best claim requires an exact rational/algebraic certificate.
Floating optima remain heuristic.

## Unique adversarial falsifier

For `n=3` and support size `m=2,...,6`, perform a small CPU-only exact/interval
assisted search against conjectures from H1.  Search may produce only:

- an exact lower-bound witness;
- a counterexample to a proposed lemma or upper formula; or
- proof-route diagnostics.

Before program execution, write `validation/planarsel_k0/SEARCH_SPEC.md` and
tests for known feasible cases, degenerate/collinear inputs, exact numerator
enumeration, invariance, and floating-versus-exact witness re-evaluation.
Solver non-hit, random non-hit, timeout, or local optimality is never an upper
bound.  Evidence labels are `EXACT RATIONAL`, `EXACT ALGEBRAIC`, `INTERVAL
ENCLOSURE`, and `HEURISTIC`.

## Upper-bound fatal gates

Any statement `F(2,3)<=c` or `F(2,n)<=c_n` must cover:

1. all finite support sizes;
2. collinear and degenerate configurations;
3. unbounded coordinates before legal normalization;
4. irrational positive masses;
5. nonattained suprema;
6. vanishing-mass support points and support-selection discontinuity;
7. rare atoms escaping to infinity;
8. repetitions in the selected sequence.

Any compactness, minimax, or duality step must prove its topology and required
semi-continuity.  An unproved extremizer support-size bound is fatal to a
global upper theorem.

## Proof audit

Every important lemma receives an implication audit, assumptions-used ledger,
degenerate/two-point/collinear/rare-atom checks, hand checks for support sizes
2--4, attempted counterexample, comparison with the frozen falsifier, a second
route where available, and an explicit most-likely-failure statement.

## Literature protocol

- Governing sources: both Hanneke--Moran--Shlimovich--Yehudayoff COLT 2025
  works, complete text, appendices, and proofs.
- At most 15 additional primary full texts, through
  `2026-08-12T23:59:59+08:00`.
- Required lineages: equal-weight/approximate Caratheodory; Maurey empirical
  method; Steinitz/vector balancing; integer Caratheodory; barycentric
  approximation with repetitions; optimal/empirical-measure quantization;
  mean coresets/data selection/compression; Chebyshev-type quadrature/equal-
  weight cubature; and post-2025 citations/follow-ups.
- Compare closest theorems by input, selectable set, weight restriction,
  repetition, moment normalization, dimension, quantifiers, and conclusion.
- Search non-hits have zero novelty value.  A simple reparameterization that
  already gives `F(2,3)` or all planar `n` triggers Terminal D.

## Legal terminals

- A: `PLANARSEL-K0 KERNEL SIGNAL — SHARP GENERAL PLANAR CHARACTERIZATION`.
- B: `PLANARSEL-K0 PROVISIONAL KERNEL SIGNAL — EXACT F(2,3) PLUS REUSABLE STRUCTURAL THEOREM`.
- C: `PLANARSEL-K0 PARTIAL MATHEMATICAL RESULT — ISOLATED CELL OR NONMATCHING BOUND; PARK WITHOUT IDEA CREDIT`.
- D: `PLANARSEL-K0 KILL — DIRECT COLLISION, FALSE FORMULATION, OR STANDARD COROLLARY`.
- E: `PLANARSEL-K0 INCONCLUSIVE — PARK WITHOUT CREDIT`.

A/B require all stipulated proof, collision, structural, and ICLR quality
gates.  C/E create no Idea.  No route failure or finite search non-hit closes
the public problem.

## Theorem-drift prohibitions

No weighted selected mean, randomized selection, changed loss, approximate
score/steering continuation, paper writing, abstract, Introduction, large
experiment, PLANARSEL-K1, automatic Idea, replacement topic, or post-result
change to H1, L1--L3, falsifier, targets, or terminal bar.

## Observation state and immutability

Observed before freeze: the PI prompt, the accepted NORMGAP terminal and its
four controlling hashes, and project administrative state.  Not observed
before freeze: either PLANARSEL source full text, any new PLANARSEL derivation,
search result, new citation/follow-up conclusion, candidate formula, collision
verdict, or terminal.

This protocol is immutable after hashing.  If it is internally wrong, the
kernel terminates rather than silently amending it.
