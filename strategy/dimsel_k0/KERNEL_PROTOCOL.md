# DIMSEL-K0 result-blind kernel protocol

**Lineage:** `DIMSEL-K0 — FIRST DIMENSIONAL BOUNDARY IN EQUAL-WEIGHT MEAN DATA SELECTION`

**Freeze time:** `2026-08-13T12:27:51.0746635+08:00`

**Status:** immutable after the SHA-256 is entered in `DECISION_LOG.md`; no
amendment is permitted.  At freeze time no DIMSEL derivation, computation,
new literature search, collision verdict, certificate, counterexample, or
terminal had been observed.

## 1. Exact object and competing hypotheses

For a finitely supported distribution `P` on `R^3` with mean `mu`, define

```
R_3(P) = min_{x_1,x_2,x_3 in supp(P)}
         ||(x_1+x_2+x_3)/3-mu||_2^2
         / E_P ||X-mu||_2^2,
```

where repetitions are allowed and only positive-mass support points are
selectable.  The object is

```
F(3,3) = 1 + sup_P R_3(P),
```

including arbitrary finite support, nonattainment, affine degeneracy and
vanishing-mass limits.  The competing hypotheses are fixed as:

- `H_=`: `F(3,3)=6/5`, equivalently `sup_P R_3(P)=1/5`;
- `H_>`: `F(3,3)>6/5`.

Neither is the default.  A finite search non-hit never supports `H_=`.

## 2. Source support reduction and direction audit

The governing source's Proposition 2 is used only as a known reduction: in
dimension three, every distribution may be replaced pointwise by one supported
on at most four original support points with the same mean and no larger
variance.  Because the selectable support is a subset of the original one, its
best three-point mean error cannot be smaller.  Thus the reduced ratio is at
least the original ratio: numerator weakly increases and denominator weakly
decreases.  An upper bound for every four-atom reduction therefore implies the
same upper bound for every original distribution.  This implication and its
zero-variance exception must be re-audited; it receives no novelty credit.

## 3. Four-category formulation

For four affinely independent atoms, translate atom zero to the origin and use
the other three edge vectors as coordinates.  Let

```
p=(p1,p2,p3)^T,  p0=1-p1-p2-p3,
M(p)=diag(p)-p p^T,
Gamma_3^(4)={q=(k1/3,k2/3,k3/3): k_i>=0 integers,
             k1+k2+k3<=3}.
```

There are exactly 20 count vectors.  For every Gram matrix `G>=0`,

```
R_3(p,G)=min_q (q-p)^T G(q-p) / tr(G M(p)).
```

For interior `p`, the frozen minimax/CD claim to prove is

```
V_3(p)=sup_{G>=0,tr(GM)=1} min_q tr(G(q-p)(q-p)^T)
      =inf_{alpha in Delta(Gamma)} lambda_max(
         M^(-1/2) [sum_q alpha_q(q-p)(q-p)^T] M^(-1/2)).
```

Accordingly, `H_=` is equivalent to existence, for every interior mass vector,
of a legal count law satisfying

```
sum_q alpha_q(q-p)(q-p)^T <= M(p)/5.                 (CD4)
```

The proof must include compactness, bilinear minimax, primal/dual witness
schemas, face reduction and all singular limits.  Since `Sym_3` has dimension
six and the moment set is connected only by convex mixing, the uniform safe
Caratheodory bound is seven counts.  A smaller affine dimension may be used
only after proof.

## 4. Frozen lower-construction families

All four families below are fixed before computation.  Every report must list
all 20 losses, the exact numerator and variance, normalized ratio, dimension,
and whether the construction extends parametrically.

1. **Embedded planar/two-point equality.**  Zero-mass fourth category with the
   audited planar equality distributions; perturbation into the interior is
   allowed only as a lower-bound limit and may not be called full-dimensional.
   Gram forms may be rank one or rank two.
2. **One-dominant tetrahedral family.**  Masses `(1-3a,a,a,a)` for
   `0<a<1/3`, with regular, needle, sliver, rank-deficient and general
   tetrahedral Gram forms.  The symmetric regular subfamily must be solved
   symbolically before interpreting numerical geometry.
3. **Two-level family.**  Up to permutation, masses `(a,a,b,b)` with
   `a+b=1/2`, `a,b>0`, and regular, block-anisotropic, needle and sliver Gram
   forms.  Crossings of `3p_i` and `6p_i` through integers are mandatory.
4. **Fully asymmetric family.**  Ordered rational interior masses with no two
   equal, combined with rank-one, rank-two, positive-definite, highly
   anisotropic, needle and sliver Grams.  Seeded local optimization may propose
   witnesses but cannot certify them.

## 5. Exact dimension-separation falsifier

The falsifier precedes any positive atlas.  Its frame covers interior rational
masses, one-small-mass limits, equality/two-level masses, `3p_i` and `6p_i`
crossings, regular/needle/sliver tetrahedra, ranks one through three, extreme
anisotropy and SDP active-set switches.

A legal `H_>` certificate requires:

- rational or explicitly algebraic interior `p`;
- rational or explicitly algebraic `G>=0`;
- exact proof that `tr(GM)>0`;
- an exact table of all 20 losses;
- exact strict inequality `min_q loss_q > tr(GM)/5`.

Every floating candidate must be rationalized and replayed with exact
arithmetic.  Solver failure, infeasibility status, timeout, random non-hit,
grid coverage and a boundary sequence are not certificates.

## 6. Unique main route: H4

The only positive route is

> `H4 — FOUR-CATEGORY DENOMINATOR-THREE COVARIANCE DOMINATION`.

Before deepening, compare only these internal mechanisms:

1. **Biased face peeling:** invariant `E Q=p`; first obligation is a biased
   law whose target-centered off-diagonal terms cancel while the small category
   is omitted on a controlled event; candidate support is a planar certificate
   plus counts on one adjacent face; likely failure is a bias-square term not
   dominated in Loewner order.  It may reuse the form, not the closed H2
   search.  Generalization would require a `d+1`-category peeling induction.
2. **Seven-count moment certificate:** invariant is (CD4), not coordinatewise
   variance; first obligation is one ordered-simplex cell with at most seven
   legal counts and globally nonnegative exact weights; candidate support is an
   affinely independent set of count moment matrices; likely failure is a
   sign-changing barycentric coefficient.  The relation to PLANARSEL is only
   the certificate language.  Generalization requires a controlled
   `Sym_d`-support atlas rather than planar basis reuse.
3. **Virtual finite-population/dependent rounding:** invariant is
   target-centered second moment `<=M/5`; first obligation is an explicit
   size-six population or biased mixture representing arbitrary `p`; candidate
   law draws three without replacement from virtual categorical counts and
   mixes adjacent populations; likely failure is between-population bias
   covariance.  It extends to `d<=n` only if denominator `2n` mixing preserves
   the `1/(2n-1)` constant.

Only the mechanism that first produces an exact nonstandard lemma may be
deepened.  If none does, the recorded first failed implication controls the
partial/inconclusive terminal.  No second object or substitute route may be
created.

## 7. Reverse-theorem audit for LD

Every exact lemma must state whether it is confined to four categories and
denominator three; whether it has a `d+1`-category/denominator-`n` form; why
`2n-1` appears; where `d<=n` is used; what predicts the eventual transition to
the high-dimensional `1/n` radius; and whether the result is only an isolated
cell.  This round does not claim or prove the full LD conjecture.

## 8. Collision budget

At most twelve new primary full texts may be inspected.  The mandatory search
families are sharp simplex covering/equal-weight Caratheodory, probability-type
quantization, covariance-dominating rounding, underdispersed categorical
counts, balanced sampling, cubature/Chebyshev quadrature, simplex-lattice
covering, optimal design/moment matching, fixed-denominator apportionment, and
2025--2026 citations or successors to the governing source.  Synonyms include
tetrahedral barycentric rounding, simplex type lattice, covariance-scaled
covering, denominator-three empirical measure, and matrix moment domination.
Every closest theorem is compared by object, input, quantifiers, assumptions,
constant and conclusion.  Search non-hit gives no novelty credit.

## 9. Evidence hierarchy

1. exact symbolic/rational proof with independently replayed certificates;
2. certified interval bound with stated enclosure and outward rounding;
3. floating solver output or heuristic search;
4. non-hit/timeout/solver status, which has no theorem implication.

Scalar trace, coordinatewise variance, grids, or target/covariance
substitution cannot be promoted into Loewner or continuum claims.

## 10. Terminal gates

- **A — dimension stability:** exact `F(3,3)=6/5`, complete CD4 proof,
  non-colliding reusable four-category structure, and at least one genuine
  dimension principle that survives beyond the cell.
- **B — dimension separation:** exact full-dimensional strict counterexample
  or sharp structural lower bound, plus an infinite family or explicit phase
  mechanism and collision clearance.  A matching upper bound is preferred.
- **C — isolated exact cell:** exact value, but no reusable dimension
  mechanism.
- **D — structural partial:** an exact dimensional mechanism is identified,
  but the cell remains unresolved.
- **E — kill:** direct collision or false four-category/minimax formulation.
- **F — inconclusive:** no certified advance; in particular, a search non-hit
  or failed proof route cannot establish `H_=`.

Exactly one terminal controls.  Terminals A/B may raise formal progress to at
most 20%; C--F carry no Idea or paper credit.

## 11. Prohibitions

No protocol amendment; theorem drift; PLANARSEL-K3; H2 reopening; continued
planar core-basis search; absent-category count; silent oracle or support
assumption; full proof beyond this cell; paper, abstract or Introduction;
DIMSEL-K1; experiment; autonomous replacement direction; or novelty/Idea/
Program/paper claim is authorized.  `PROJECT_STATE.md` must be the final file
written, followed only by read-only verification.
