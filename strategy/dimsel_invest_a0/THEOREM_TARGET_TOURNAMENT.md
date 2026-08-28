# DIMSEL-INVEST-A0 frozen-target tournament

All aspirational statements retain the protocol labels
`CANDIDATE / UNPROVED / NOT NOVELTY-CLEARED`.  The four targets are compared
as distinct research programs, not renamed versions of one idea.

## T1 — Full low-dimensional stability

1. **Exact statement.** For every `n>=1`, `1<=d<=n` and every finite
   positive-variance law on `R^d`, `F(d,n)=2n/(2n-1)`.
2. **ML significance.** A dimension-robust exact guarantee for choosing `n`
   equal-weight training examples for the mean ERM.
3. **Surprise.** The one-dimensional improvement would survive every dimension
   up to the sample budget.
4. **Closest theorem.** Hanneke et al. Theorem 1/Proposition 2; Tinarrage
   Theorem 3 under outer-radius normalization.
5. **Collision risk.** High adjacency but no same-normalization theorem found.
6. **Assumptions.** Native finite population, original support, repetition,
   equal weights; no extra oracle.
7. **Lower status.** The inherited `2n/(2n-1)` lower bound is sharp in `d=1`.
8. **Central bridge.** All-mass categorical CD at `1/(2n-1)`.
9. **Dependency graph.** Support reduction -> categorical CD -> Gram trace ->
   one-dimensional lower bound.
10. **Falsification route.** The frozen direct `d=n=4` 70-count SDP.
11. **Algorithmic consequence.** A finite SDP or explicit count-law selector
   for every reduced mass vector.
12. **Reviewer-2 rejection.** The statement is false: the exact A0 witness has
   `V_4=263/1824>1/7`.
13. **Weak-version floor.** Restricting to the already solved cells is below
   the paper floor.
14. **CPU feasibility.** Finite cells are CPU-feasible; the false continuum
   theorem is not a proof target.
15. **Conditional ICLR probability.** `0` for the frozen statement.
16. **Value versus null.** Negative: further investment in T1 would ignore a
   certified counterexample.

**Disposition:** `KILL`.

## T2 — Diagonal stability law

1. **Exact statement.** For every appropriate integer `n`,
   `F(n,n)=2n/(2n-1)`, with a structural explanation of the diagonal.
2. **ML significance.** Would identify equality of dimension and selection
   budget as a stable design boundary.
3. **Surprise.** Low-dimensional gains would persist exactly on the diagonal.
4. **Closest theorem.** Tinarrage Theorem 3 and Bomze Theorem 9 give sharp
   dimension/sample formulas in different normalizations.
5. **Collision risk.** High conceptual collision risk; no direct theorem.
6. **Assumptions.** Same native interface as T1.
7. **Lower status.** Sharp at `n=1,2,3` through inherited assets, not all `n`.
8. **Central bridge.** A dimension lift preserving CD on the diagonal.
9. **Dependency graph.** Base cells -> category lift -> all-`n` induction ->
   lower equality.
10. **Falsification route.** The same frozen `n=d=4` direct SDP.
11. **Algorithmic consequence.** An inductive selector at each diagonal cell.
12. **Reviewer-2 rejection.** The first untested diagonal cell already fails:
   `F(4,4)>=2087/1824>8/7`.
13. **Weak-version floor.** Three diagonal cells are a table, not a law.
14. **CPU feasibility.** The refutation is exact and CPU-scale.
15. **Conditional ICLR probability.** `0` for the frozen statement.
16. **Value versus null.** Negative; no defensible stability program remains.

**Disposition:** `KILL`.

## T3 — Dimension-transition theorem

1. **Exact statement.** Define
   `d_c(n)=max{d:F(d,n)=2n/(2n-1)}` and determine it exactly, or give matching
   upper/lower asymptotics plus a strict post-boundary family.
2. **ML significance.** Identifies when an equal-weight data selector loses the
   low-dimensional benefit and must pay a dimension-dependent penalty.
3. **Surprise.** A0 reverses the diagonal-stability explanation: dimension four
   already separates two categorical modes.
4. **Closest theorem.** Hanneke et al.'s low/high-dimensional gap and
   Tinarrage's dimension-dependent sharp outer-radius formula.
5. **Collision risk.** Moderate-to-high explanatory collision; no same
   variance-normalized boundary located.
6. **Assumptions.** Native input only; monotonicity in `d` follows by embedding.
7. **Lower status.** Inherited `F(2,4)=8/7` and A0's strict `d=4` witness imply
   only `2<=d_c(4)<=3`.
8. **Central bridge.** A low-side all-mass upper theorem matched to a
   post-boundary lower family.
9. **Dependency graph.** Monotonicity -> candidate boundary -> uniform upper
   below it -> parameterized Gram lower above it -> selector consequence.
10. **Falsification route.** Disprove a proposed boundary with an exact finite
    mass/Gram pair on either side.
11. **Algorithmic consequence.** A selector construction below the boundary
    and an impossibility certificate above it.
12. **Reviewer-2 rejection.** One strict cell is not a transition theorem;
    upper and lower sides presently require independent techniques.
13. **Weak-version floor.** Even resolving `d_c(4)` by proving one more cell is
    likely below the frozen paper floor.
14. **CPU feasibility.** Microcosms are CPU/symbolic; the continuum bridge is
    mathematical.
15. **Conditional ICLR probability.** About `0.15` for a matching paper-level
    theorem under a new formulation audit; this is a decision estimate, not a
    scientific fact.
16. **Value versus null.** The exact reversal justifies considering a tightly
    scoped future pivot design, but current two-breakthrough structure does not
    beat the null option.

**Disposition:** `PIVOT CANDIDATE ONLY — NOT SELECTED OR AUTHORIZED`.

## T4 — Category-splitting characterization

1. **Exact statement.** Give a necessary-and-sufficient or near-tight
   PSD/marginal condition for lifting a denominator-`n` categorical CD
   certificate after splitting a category.
2. **ML significance.** Would turn a finite selector into a reusable
   dimension-lifting design rule.
3. **Surprise.** Direct CD feasibility and canonical split feasibility need not
   agree.
4. **Closest theorem.** Pivotal/cube sampling, dependent rounding and the
   law-of-total-variance split identity.
5. **Collision risk.** The identity itself is standard; only a sharp iff
   characterization could be distinctive.
6. **Assumptions.** Native masses/counts, with any marginal condition required
   to be observable from the certificate.
7. **Lower status.** Exact cap `p_r<=7/16` for the frozen root condition; no
   general necessity theorem for arbitrary split couplings.
8. **Central bridge.** Replace independent binomial splitting by a complete
   description of feasible child couplings.
9. **Dependency graph.** Parent moment cone -> split coupling cone ->
   projection/extension theorem -> ML selector.
10. **Falsification route.** A direct-feasible child with every proposed split
   condition infeasible, or conversely.
11. **Algorithmic consequence.** A feasibility test and constructive lift.
12. **Reviewer-2 rejection.** The uniform five-mass already kills the frozen
    canonical route; a broader coupling theorem is a new research object.
13. **Weak-version floor.** The split identity plus `7/16` obstruction is a
    useful lemma, not a paper.
14. **CPU feasibility.** Fixed cones are CPU-feasible; an all-mass iff theorem
    remains nonstandard.
15. **Conditional ICLR probability.** About `0.08` under the present evidence.
16. **Value versus null.** Below null: success needs a replacement route that
    A0 was forbidden to invent after observing failure.

**Disposition:** `PARK`; no automatic reformulation.

## Tournament conclusion

T1 and T2 are false.  T4's frozen mechanism is exactly non-universal.  T3 is
the only scientifically coherent pivot recipient, but it has not passed the
single-breakthrough or paper-floor gates and is not selected in A0.

