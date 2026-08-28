# Gate 0 — native-interface and external-dependency audit

**Audit status:** `PASS WITH MANDATORY WORDING BOUNDARIES`.

This audit precedes every A1 probe and new literature conclusion.  It checks
that the accepted DIMTRANS-K0 theorem is a theorem about the governing ML
object, rather than only about an auxiliary categorical SDP.

## 1. Governing native object

For a finite multiset `D={z_1,...,z_N}` in `R^d`, let

\[
 L_D(h)=N^{-1}\sum_i\lVert h-z_i\rVert_2^2,
 \qquad L_D^*=\min_h L_D(h),
\]

and let `L_D^*(n)` minimize `L_D` at the average of a length-`n` sequence
drawn from `D`.  The sequence may repeat points and every selected point has
weight exactly `1/n`.  The learner sees the finite population; it receives no
new point, arbitrary convex weight, hidden mean, sampling oracle or
without-replacement relaxation.

For the associated finitely supported law `P`, mean `mu` and positive
variance `V`, Hanneke--Moran--Shlimovich--Yehudayoff Lemma 12 gives

\[
 {L_P^*(n)\over L_P^*}=1+
 {\min_{x_1,\ldots,x_n\in\operatorname{supp}P}
 \lVert n^{-1}\sum_jx_j-\mu\rVert_2^2\over V}.
\]

Thus the project notation `F(d,n)` is the worst-case native loss ratio over
finite positive-variance populations in `R^d`.  Degenerate populations have
ratio one by the governing convention and cannot raise the supremum.

## 2. Exact inherited external dependencies

| Dependency | Precise use | What A1 does **not** infer |
|---|---|---|
| Governing paper, Lemma 12 | squared-loss/mean-error identity | no new selection theorem |
| Governing paper, Proposition 2 and Appendix A.2 | reduction to at most `d+1` original support points, same mean and no larger variance | no novelty for support reduction; no arbitrary replacement atoms |
| Governing paper, Theorem 1 | `F(1,n)=2n/(2n-1)` for every `n>=1` | no result for `d>1` |
| Governing paper, Proposition 20 | universal lower benchmark and coarse upper bound | no equality above dimension one |
| Governing paper/open-problem note | same repetition/equal-weight interface and open fixed cells as of COLT 2025 | an open statement is not current novelty evidence |
| PLANARSEL project authority | exact `F(2,2)=4/3` | no `F(2,n)` theorem for all `n` |
| DIMSEL-K0 project authority | exact `F(3,3)=6/5` | no `F(3,n)` theorem for all `n` |

The small diagonal cells are therefore heterogeneous dependencies: `n=1`
is source-proved; `n=2,3` are independently audited project theorems.  They
must not all be attributed to one external theorem.

## 3. Categorical reduction and native lift

After the source-backed support reduction, write the at-most-`d+1` positive
masses as `p`, legal repeated equal-weight count frequencies as

\[
 \mathcal Q_{m,n}=\{k/n:k\in\mathbb Z_+^m,\ \mathbf1^Tk=n\},
\]

and the categorical covariance as
`M(p)=diag(p)-pp^T`.  If the support edge Gram is `G>=0`, then

\[
 V=\operatorname{tr}(GM(p)),\qquad
 \text{count error}=(q-p)^TG(q-p).
\]

The categorical minimax SDP allows a probability law over legal count
vectors only as a proof certificate.  Its dual `G` is a support Gram.  A
rank-`r<=d` PSD Gram has an ordinary Euclidean factorization into support
locations in `R^d`; congruence and the trace identity then yield a native
finite-population instance.  Rational positive `p` is realized exactly by a
finite multiset after clearing denominators.  The selected count remains a
length-`n` repeated sequence of original atoms with equal weights.

Consequently DIMTRANS-K0's rank-`n` rational construction is a legal native
lower bound in `R^n`.  It does not depend on exposing the randomized primal
law to the learner: the dual says every legal deterministic count has at
least the certified loss.

## 4. Accepted theorem and quantifier boundary

The accepted native theorem is exactly

\[
 \forall n\in\mathbb Z,\ n\ge4,\qquad
 F(n,n)\ge 1+c_n>{2n\over2n-1},
\]

with the explicit rational `c_n` in DIMTRANS-K0.  It is a lower family, not
an equality for `F(n,n)`, not an upper bound, and not a claim that its
two-level population is globally worst.

Together with the exact cells `F(n,n)=2n/(2n-1)` for `n=1,2,3`, it proves an
**equality-to-strict change along the discrete diagonal at four**.  The words
`critical dimension`, `phase transition`, or `boundary` are permissible only
when immediately qualified by that discrete diagonal property.  The current
evidence does not prove:

- `F(d,n)=2n/(2n-1)` for every `d<=3` and every `n`;
- `F(d,n)>2n/(2n-1)` for every `d>=4` and every `n`;
- monotonicity in `d/n`, a continuous critical exponent, or a global formula;
- a selector algorithm, efficient construction for implicit input, or an
  exact optimizer for the worst-case population.

## 5. Assumption and boundary checks

1. **Rationality.**  Rational masses are used only to make the lower instance
   a finite multiset; they do not restrict the governing supremum.
2. **Repetition/equal weights.**  Every count in the certificate is native;
   no subset-without-replacement or nonuniform quadrature is substituted.
3. **Support access.**  Support reduction selects original atoms.  The Gram
   realization constructs the adversarial data set; it is not extra learner
   access.
4. **Rank.**  A rank-`n` Gram is admissible in dimension `n`; singular Grams
   would also be admissible in larger ambient dimensions.
5. **Faces.**  Zero-mass categories must be deleted before legal counts are
   formed.  K0 uses strictly positive masses, so no face discontinuity is
   hidden.
6. **Minimax.**  Matching exact primal and dual certificates establish only
   the selected categorical point value; the native lower conclusion needs
   only the dual and Gram lift.
7. **Computation.**  Exact rational certificates, not SDP non-hits or floating
   residuals, support the theorem.

## 6. Gate-0 disposition

The DIMTRANS-K0 result survives the native theorem dependency audit.  P0 may
enter the paper-package audit only under the bounded wording above.  P1--P3
remain aspirational alternatives and receive no support from Gate 0.

