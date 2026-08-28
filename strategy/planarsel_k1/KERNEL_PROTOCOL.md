# PLANARSEL-K1 result-blind kernel protocol

## Freeze record

- Phase: `PLANARSEL-K1 — ALL-BUDGET PLANAR DATA-SELECTION
  CHARACTERIZATION`.
- Definition/freeze time: `2026-08-12T19:40:29.1786970+08:00`.
- Starting state: `12% — NO ACTIVE IDEA; ONE AUDITED ISOLATED THEOREM
  AVAILABLE`.
- Authority: the PI separately authorized K1 after accepting and closing K0
  Terminal C.  K1 is not an automatic continuation and inherits no Idea,
  novelty, Program, paper, or allocation credit.
- Observation state: before this freeze, only the PI prompt, the immutable K0
  record, the project administrative state, and the K0 file-integrity hashes
  were read.  No K1 derivation, computation, source search, post-K0 literature
  judgment, candidate certificate, counterexample, or terminal conclusion was
  observed.

This file is immutable after its SHA-256 is recorded.  An error in this
protocol terminates K1; no amendment is allowed.

## Exact object, quantifiers, and cutoff

For every integer `n>=2` and every finitely supported probability measure
`P` on `R^2` whose listed support points have positive mass, define

\[
 \mu_P=\mathbb E_PX,\qquad V_P=\mathbb E_P\|X-\mu_P\|_2^2,
\]

and, when `V_P>0`,

\[
 R_n(P)=\frac{\min_{x_1,\ldots,x_n\in\operatorname{supp}P}
 \|n^{-1}\sum_{j=1}^n x_j-\mu_P\|_2^2}{V_P},
 \qquad F(2,n)=1+\sup_P R_n(P).
\]

The selector is an ordered support sequence; repetitions are allowed.  It is
not sampling without replacement and not a weighted coreset.  The theorem
must cover arbitrary finite support, irrational masses, collinearity,
vanishing-mass support changes, rare escaping atoms, nonattainment, and the
`V_P=0` convention.  K0's source-backed reduction to at most three original
atoms is infrastructure and receives no new credit.

For a three-category mass vector `p=(p_0,p_1,p_2)` use edge coordinates
`(p_1,p_2)` and

\[
 M(p)=\begin{pmatrix}p_1(1-p_1)&-p_1p_2\\
 -p_1p_2&p_2(1-p_2)\end{pmatrix},\quad
 \Gamma_n=\{k/n:k\in\mathbb Z_{\ge0}^3,\ \sum_i k_i=n\},
\]

with `A_q(p)=(q_{1:2}-p_{1:2})(q_{1:2}-p_{1:2})^T`.
The source/collision cutoff is `2026-08-12T23:59:59+08:00`; only primary
full texts may determine theorem-level collision status.

## Main conjecture

The result-blind target is

\[
 \boxed{F(2,n)=\frac{2n}{2n-1}\quad\text{for every integer }n\ge2},
\]

equivalently `R_n(P)<=1/(2n-1)` for every admissible planar `P`.  The target
is not presumed true.  The known exact cells `n=2` (source) and `n=3` (K0),
and the existing matching lower families for every `n`, are fixed inputs.

## First gate: exact minimax / covariance-domination equivalence

Before any all-`n` construction is credited, prove or refute, for every
interior `p`,

\[
 \sup_{G\succeq0,\ \operatorname{tr}(GM)=1}
 \min_{q\in\Gamma_n}\operatorname{tr}(GA_q)
 =\inf_{\alpha\in\Delta(\Gamma_n)}
 \lambda_{\max}\!\left(M^{-1/2}\left[\sum_q\alpha_qA_q\right]M^{-1/2}\right).
\]

The audit must name the applicable finite-dimensional minimax/separation or
strong-duality theorem; prove convexity, compactness, and normalization;
handle singular `M` and boundary masses by a justified reduction or limiting
argument; distinguish a sufficient certificate from a necessary-and-
sufficient one; determine the exact affine dimension for Caratheodory support
and whether at most four active count vectors always suffice; and specify
independently checkable primal and dual witnesses.  A failed equivalence is a
terminal trigger, not an invitation to change the object.

The target certificate is

\[
 \exists\alpha\in\Delta(\Gamma_n):\quad
 \sum_q\alpha_qA_q(p)\preceq \frac1{2n-1}M(p).\tag{CD}
\]

## Pre-registered falsifier for n=4,5,6

Before a large all-`n` proof attempt, attack `n=4,5,6`.

- A legal refutation is rational/algebraic `p` and `G\succeq0`, plus an exact
  check of every `q\in\Gamma_n`, with strict normalized minimum above
  `1/(2n-1)`.
- A legal fixed-`n` positive theorem requires a complete mass-simplex atlas,
  active count-vector basis, nonnegative coefficient formulas, exact `2x2`
  PSD principal-minor checks, cell coverage, boundary compatibility, and
  permutation symmetry.  This is required at least for attempted `n=4,5`.
- Tests and certificate schemas precede enumerator/search implementation.
  Required outputs are the worst `p`, `G`, active `q`, slack, eigenvalue, and
  every rational/interval/floating residual.
- Random or grid non-hit, timeout, solver failure, infeasible status without a
  mathematical certificate, and local optimality are not evidence for the
  conjecture.

## Unique scientific route

The only scientific route is

`H1 — THREE-CATEGORY COVARIANCE-DOMINATING ROUNDING`.

Its single obligation is to construct, for every `p in Delta_2` and every
`n>=4`, a distribution on denominator-`n` count vectors satisfying (CD).
Three internal techniques may be compared but may not become replacement
objects:

1. cyclic/systematic/dependent rounding;
2. a finite atlas based on `floor(np_i)`, fractional parts, and mass order;
3. induction, splitting, or recursion from `n` to `n+1`.

Before deepening any technique, record its invariant, first indispensable
lemma, expected certificate support, likely failure point, and relation to
K0's two-chart certificate.  At most one technique may be deepened: the first
one yielding an exact nonstandard lemma.  Its failure may not change the
constant or theorem quantifiers.

The audit must explicitly test boundary masses, integer-cell crossings,
equal masses, rank-one and extremely anisotropic `G`, active-basis changes,
bias (`E q != p`), centered second moment versus covariance, off-diagonal PSD
control, parity, K0 corner failure, fixed-`n` versus all-`n` uniformity, and
the zero-credit support reduction.  If successful, the proof must explain the
structural source of `2n-1`.

## Collision budget

Use the K0 sources plus at most 15 new primary full texts through the cutoff.
Required communities are Tinarrage's sharp simplex covering; pivotal,
balanced/cube, and systematic sampling; dependent/pipage/swap rounding;
controlled randomized rounding; apportionment/quota rounding; vector
discrepancy and Steinitz; equal-weight quadrature/empirical quantization; and
probability-vector covariance rounding.  For every closest theorem compare
the probability/count object, bias, repetition, matrix versus scalar
guarantee, normalization, constant, all-`n` quantifier, and whether it directly
implies (CD).  Search non-hits give no novelty credit.  A direct theorem or
standard reduction triggers Terminal E.

## Evidence hierarchy

From strongest to weakest:

1. `EXACT SYMBOLIC/RATIONAL PROOF`: finite identities, inequalities, and all
   quantifiers proved in human-checkable form;
2. `EXACT ALGEBRAIC CERTIFICATE`: defining polynomials/isolation data and
   exact sign verification;
3. `INTERVAL-CERTIFIED`: outward-rounded enclosures with complete domain
   coverage and strictly signed margins;
4. `HEURISTIC FLOAT`: conjecture generation or falsifier candidate only;
5. `SEARCH NON-HIT / SOLVER STATUS`: diagnostic only and never mathematical
   evidence.

Every claimed counterexample requires independent optimality, PSD,
all-count-vector, normalization, and strict-slack certificates.  Every
positive computational claim requires proof of finite reduction and domain
coverage.

## Terminal gates

- **A:** `PLANARSEL-K1 KERNEL SIGNAL — EXACT ALL-BUDGET PLANAR
  CHARACTERIZATION`.  Requires a complete proof of
  `F(2,n)=2n/(2n-1)` for all `n>=2`, constructive selector, matching lower
  bound, controlling mechanism, theorem-level noncollision, and Reviewer-2
  clearance.  State becomes `30% — ACTIVE SOURCE-DERIVED PRE-IDEA;
  ALL-BUDGET THEOREM CERTIFIED`.
- **B:** `PLANARSEL-K1 KERNEL SIGNAL — SHARP REFUTATION AND NEW PLANAR PHASE
  STRUCTURE`.  Requires an exact counterexample and a new controlling
  quantity, sharp cell, or infinite family that structurally changes the
  conjecture, plus noncollision.  State is at most `25% — ACTIVE
  SOURCE-DERIVED PRE-IDEA; ORIGINAL CONJECTURE REFUTED STRUCTURALLY`.
- **C:** `PLANARSEL-K1 STRUCTURAL PARTIAL — REUSABLE DUALITY OR
  INFINITE-REGIME THEOREM, PARK PENDING PI`.  Requires a certified result
  strictly beyond K0 and reusable for infinitely many `n`; progress remains
  12 percent unless the PI later changes it.
- **D:** `PLANARSEL-K1 ISOLATED SMALL-N EXTENSION — PARK WITHOUT IDEA
  CREDIT`.  Applies only to a fixed-`n` theorem/atlas or numerical pattern.
- **E:** `PLANARSEL-K1 KILL — DIRECT COLLISION OR FALSE SCIENTIFIC PREMISE`.
- **F:** `PLANARSEL-K1 INCONCLUSIVE — NO CERTIFIED ADVANCE BEYOND K0`.

Only one terminal may control.  Route failure or a search non-hit never means
the conjecture is false.

## Theorem-drift and allocation prohibitions

No weighted selector, sampling-without-replacement replacement, changed
normalization/loss/dimension, restricted geometry presented as the global
object, hidden unbiasedness assumption, weakened constant, asymptotic-only
substitution, new direction, PLANARSEL-K2, Idea declaration, paper, abstract,
Introduction, or experiment is authorized.  No K0 file may change.  K1
terminates within this protocol; failure does not authorize a scientific
pivot.
