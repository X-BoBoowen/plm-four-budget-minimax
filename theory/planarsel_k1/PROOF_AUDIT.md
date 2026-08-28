# Independent proof audit

## Implication audit

### 1. Planar input to three categories

The source convex-function Caratheodory proposition preserves the mean,
uses original support points, decreases variance, and removes selectable
options.  Thus proving the categorical upper bound would prove the original
planar bound.  K1 does not re-credit this ancestor.

### 2. Scalar worst geometry to the SDP

For interior `p`, congruence by `M^{1/2}` maps normalized PSD geometries
bijectively to `2x2` density matrices.  Both this set and the finite
probability simplex are compact convex sets, so finite-dimensional von
Neumann/Sion minimax applies to the bilinear payoff.  The inner maximum is a
top eigenvalue.  No direction of the equality relies on Slater numerics.

**Most likely hidden error checked:** on a boundary face, the unreduced
`G`-domain is not compact.  The proof explicitly deletes the zero-mass,
unselectable category before minimax.

### 3. Eigenvalue form to (CD)

`lambda_max(M^{-1/2}SM^{-1/2})<=c` is equivalent by congruence to `S<=cM`.
This establishes necessity and sufficiency, not only sufficiency.  Bias is
included because `S` is centered about `p`.

### 4. Four-vector support

The certificate matrix lies in the convex hull of matrices `A_q` in the
three-dimensional vector space `Sym_2`.  Affine-hull Caratheodory gives
`r(p,n)+1<=4`.  The audit rejects the tempting but false inference that the
two-dimensional domain of `q` permits only three active matrices.

### 5. Half-population identity

The finite population has exactly `2n` balls and the sample has exactly `n`.
Indicator covariance, or direct multivariate-hypergeometric moments, gives

\[
 \operatorname{Cov}(K)=n(2n-n)/(2n-1)M(p)=n^2M(p)/(2n-1).
\]

The generated rational weights independently sum to one and reproduce every
matrix entry.  Sampling without replacement is not a change to the original
learner: it constructs a probability distribution over legal repeated
category counts, after which one deterministic count vector is selected by
the averaging argument.

**Second route:** direct expansion of
`alpha_k=prod_i binom(2np_i,k_i)/binom(2n,n)` yields the same first and second
factorial moments.  The code verifies the resulting (CD) matrix entrywise.

### 6. Bias-necessity threshold

For an unbiased legal count, `E K_i=np_i`.  The pointwise integer inequality
`K_i^2>=K_i` gives the exact minimum variance lower bound when the mean is
below one.  Comparing only the necessary diagonal of (CD) yields
`p_i>=1/(2n)`.  The conclusion is deliberately one-way: it does not say that
all masses above the threshold admit an unbiased matrix certificate.

### 7. Computational evidence

The fixed-`p` floating optimizer uses a finite lower-envelope candidate set,
but its floating evaluation is labeled heuristic.  Exact rational rechecks
enumerate every count.  None has positive slack, so no counterexample is
claimed.  Equality-basis enumeration at rational mass points lacks a proof of
continuous cell coverage and is not called an atlas.

## Adversarial edge cases

| Case | Audit |
|---|---|
| `p_i->0` | active-face limit and rare positive masses are distinguished; the latter require bias below `1/(2n)`. |
| `p_0=p_1` or all equal | permutation-symmetric hypergeometric proof; balanced `n=6` exact certificate. |
| rank-one `G` | included in the primal set and exactly rechecked for `n=5,6`. |
| extremely anisotropic `G` | no condition-number assumption; normalized density-matrix disk includes its boundary. |
| cell crossing | no continuity claim is made from discrete rational bases. |
| centered moment vs covariance | equality only under proved unbiasedness; otherwise squared bias is retained. |
| PSD from diagonal bounds | never used; rational principal minors decide each matrix certificate. |
| odd/even `n` | half-population size `2n` works for both; no extrapolation from balanced divisibility. |
| nonattainment / arbitrary original support | handled by the pointwise source reduction, not by compactness over all distributions. |

## Fatal-gap verdict

The global all-mass theorem still needs a biased interpolation lemma that
controls the entire `2x2` Loewner matrix.  This is an independent, unproved
mathematical obligation.  It cannot be replaced by negative correlation,
coordinatewise variance, rational-grid density, or solver non-hit.  Hence a
Terminal A proof claim would be invalid.

## Audit classification

- Minimax/CD theorem: `EXACT SYMBOLIC PROOF`.
- Four-support theorem: `EXACT SYMBOLIC PROOF`.
- Half-population regime and bias threshold: `EXACT SYMBOLIC/RATIONAL PROOF`.
- `n=4,5,6` non-hit and basis patterns: `HEURISTIC FLOAT / EXACT ISOLATED
  CHECKS`, not continuous theorems.
- Global conjecture: unresolved.
