> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLANARSEL-K1 — Adversarial Reviewer-2 Audit

## Controlling recommendation

`PARK AS TERMINAL C.`

K1 contains a correct and reusable structural partial: the minimax/CD
equivalence, an all-budget half-population hypergeometric certificate, and a
sharp obstruction showing why globally unbiased rounding cannot cover rare
coordinates.  It does **not** prove the advertised all-mass theorem, does not
refute it, and does not yet meet the paper floor.

## Mandatory questions

### 1. Is an all-n theorem merely a restatement of known rounding theory?

No all-\(n\), all-mass theorem was obtained.  The certified half-population
construction is standard multivariate-hypergeometric sampling and should receive
no novelty credit.  The surveyed dependent/pipage/cube/pivotal/apportionment
results do not directly supply the target centered Loewner inequality with the
constant \(1/(2n-1)\), but search non-hit is not novelty evidence.  A future
claim would still require a theorem-level collision audit against survey
sampling and probability-vector rounding.

### 2. Is the minimax equivalence routine SDP duality?  Where is the real content?

Yes.  After congruence by \(M(p)^{1/2}\), it is a finite-dimensional bilinear
minimax identity over density matrices and the simplex.  Correct handling of
singular faces and the Caratheodory dimension is useful audit work, not a paper
contribution.  The real unresolved content is construction of a biased
count-vector law satisfying the full matrix inequality uniformly in the rare
mass regime.

### 3. Does the piecewise construction explode with n?

The finite-atlas option was not completed.  Exact basis extraction already shows
many switching patterns on a small exploratory sample, and no uniform bound on
the number or complexity of cells was proved.  Calling such an atlas
"constructive" would therefore be empty at present.

### 4. Is the selector computable?

Only in certified regimes.  For \(2np\in\mathbb Z^3\), the hypergeometric law is
explicit and can be evaluated or sampled in polynomial time; the K0 corner
selector remains exact.  For general \(p\), K1 supplies no uniform selector.
Solving a fresh finite SDP for a fixed numerical \(p,n\) would not itself prove
the symbolic all-mass theorem and could involve \(\Theta(n^2)\) count vectors.

### 5. What is the ML meaning for pruning, coresets, or compression?

The object isolates worst-case relative excess second moment of equal-weight
planar data selection.  A sharp certificate would quantify how much a size-\(n\)
equal-weight subset/multiset can preserve every centered one-dimensional
projection simultaneously.  K1's partial results explain an arithmetic regime
and an unavoidable bias mechanism, but they do not yet yield a new general
pruning or coreset guarantee.

### 6. Is the planar result enough for a paper?

Not in its current form.  Even a complete sharp planar characterization would
need a compelling native ML consequence or a higher-dimensional boundary story
to clear a strong ICLR bar.  The present duality plus arithmetic subfamily is
well below that level.

### 7. Strongest reject-level objection

"The only complete infinite-family result is standard sampling without
replacement on a restricted arithmetic grid; the interesting rare-mass regime
and the promised all-budget selector remain open, while the SDP reformulation is
routine."  The current record has no adequate rebuttal.

## Technical attacks

1. **Boundary quantifiers.**  The unreduced dual is invalid when \(M(p)\) is
   singular because absent categories can create unbounded directions.  The
   proof correctly reduces to the active face; any statement omitting this is
   false as written.
2. **Necessity versus sufficiency.**  CD is necessary and sufficient only after
   the compact density-matrix congruence and finite minimax exchange.  A single
   covariance construction alone would prove only sufficiency.
3. **Caratheodory overclaim.**  The ambient affine dimension is at most three in
   \(\mathrm{Sym}_2\), hence at most four active counts.  A universal
   three-support claim was not proved.
4. **Covariance/second-moment confusion.**  For biased laws,
   \(\mathbb E[(q-p)(q-p)^\top]\) includes bias squared.  K1 keeps this term;
   importing an unbiased variance theorem without it is invalid.
5. **Coordinate bounds.**  Per-coordinate variance control does not imply the
   required matrix domination.  The missing lemma must control all rank-one
   directions simultaneously.
6. **Rare masses.**  If \(0<p_i<1/(2n)\), exact unbiasedness is incompatible with
   the target diagonal bound.  Any universal route that silently assumes
   \(\mathbb E q=p\) is dead.
7. **Interpolation sign.**  Randomizing a virtual half-population adds a positive
   covariance term, whereas the desired inequality needs it removed.  This is a
   real obstruction, not a bookkeeping issue.
8. **Cell boundaries.**  No proof establishes coefficient nonnegativity or
   compatibility as \(np_i\) crosses an integer.  Heuristic active-basis changes
   cannot substitute for this.
9. **Parity and arithmetic.**  The certified family is controlled by integrality
   of \(2np\), not merely parity of \(n\).  It does not cover arbitrary masses.
10. **Falsifier interpretation.**  Zero exact counterexamples among rationalized
    candidates is no evidence that the universal theorem is true.

## Credit and allocation verdict

- mathematical correctness credit: limited to the audited partials;
- novelty credit: 0;
- Idea credit: 0;
- Program credit: 0;
- paper credit: 0;
- further scientific allocation: requires a separate PI decision.

The defensible terminal is therefore:

> `PLANARSEL-K1 STRUCTURAL PARTIAL — REUSABLE DUALITY OR INFINITE-REGIME THEOREM, PARK PENDING PI`
