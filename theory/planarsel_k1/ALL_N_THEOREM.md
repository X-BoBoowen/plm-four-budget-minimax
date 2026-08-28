# All-budget theorem status

## Target verdict

The global statement

\[
 F(2,n)=\frac{2n}{2n-1}\qquad\text{for every }n\ge2
\]

is **not proved and not refuted in K1**.  No certified counterexample was
found.  The missing quantifier is every real three-category mass vector at
every `n>=4`.

## Certified K1 structural theorem

For every integer `n>=2`:

1. for every interior three-category `p`, the worst normalized planar
   quadratic error equals the covariance-domination SDP in
   `MINIMAX_DUALITY.md`, and a sharp certificate may always be represented by
   at most four count vectors;
2. if `p in Gamma_{2n}`, half-population hypergeometric sampling constructs
   an exact rational certificate

   \[
   \sum_q\alpha_q(q-p)(q-p)^T=\frac1{2n-1}M(p);
   \]

3. if some `0<p_i<1/(2n)`, no unbiased distribution on `Gamma_n` can satisfy
   that Loewner bound; any successful global construction must be biased.

Items 2--3 form an infinite-`n` regime transition outside the K0 corner
calculation.  The balanced mass vector is covered for every `n` divisible by
three, and the rare-mass obstruction is sharp at `p_i=1/(2n)`.

## Precise first unresolved implication

Let `c=1/(2n-1)`.  For an arbitrary mass vector `p`, it remains to construct
a possibly biased distribution on integer counts `K` summing to `n` such that

\[
 \operatorname{Cov}(K)+(\mathbb EK-np)(\mathbb EK-np)^T
 \preceq n^2cM(p).\tag{U}
\]

The half-population construction proves (U) exactly when `2np` is integral.
Ordinary unbiased quota rounding cannot cross a coordinate below
`1/(2n)`.  Randomly rounding a virtual `2n`-population while keeping its mean
equal to `p` adds `(1-c)Cov(R)` to the desired matrix, so it moves in the
wrong Loewner direction.  Removing that term requires a target-dependent
bias whose diagonal gain and cross covariance jointly keep a `2x2` matrix
PSD.  No route in K1 proves this biased interpolation lemma.

This is the first non-skippable failure.  It is not a solver failure, and it
does not imply that the conjecture is false.

## Selector in the certified regime

When `2np` is integral, construct the multivariate-hypergeometric weights or
enumerate their support, evaluate the at most `binom(n+2,2)` count-vector
errors in the actual Gram matrix, and output the least-error vector.  The
expected error identity proves that one candidate has error at most
`V/(2n-1)`.  For three categories this costs `O(n^2)` arithmetic evaluations;
Caratheodory compression can reduce the proof distribution to at most four
points but is unnecessary for selecting the minimum.

## Nonclaims

- Floating non-hits for `n=4,5,6` are not an all-mass theorem.
- Exact equality bases at isolated rational masses are not a mass-simplex
  atlas.
- The standard hypergeometric covariance formula is not claimed novel.
- No `F(2,4)` or `F(2,5)` exact value is claimed.
