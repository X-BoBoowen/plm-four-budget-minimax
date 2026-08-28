# Dimension-separation falsifier

## Frozen target

The preregistered attack sought an interior rational/algebraic pair `(p,G)`
with `G>=0`, positive variance, all 20 exact losses, and

\[
 \min_q(q-p)^TG(q-p)>\tfrac15\operatorname{tr}(GM).
\]

Only such a strict exact witness could establish `H_>`.

## Coverage executed

The deterministic seed was `20260813`.  The floating SDP sweep covered the
four frozen mass families, one-small-mass limits, regular/two-level/asymmetric
points, Dirichlet draws at concentrations `0.15,0.5,1,3`, integer crossings,
and ill-conditioned mass vectors.  The primal view implicitly covers
rank-one through full-rank `G`; the dual active sets record count switches.
Exact replay separately covered regular, rank-deficient, anisotropic and
fully asymmetric rational Grams.

The extended run processed 341 mass vectors.  Of these, 329 records met the
stated numerical residual filters.  Twelve solver records were invalid and
three raw values exceeded the exact feasible threshold before residual
screening; these are numerical failures near ill-conditioned faces, not
mathematical counterexamples.  The largest valid dual value was
`0.2000000000186264`; the worst valid dual PSD residual was
`-2.730328040045916e-9`.

## Exact promotion audit

Every proposed equality family was replayed using `fractions.Fraction`.
All four exact strict slacks were zero.  No strict witness was promoted.
The asymmetric replay enumerates all 20 losses and has a positive-definite
rational Gram, but is an equality witness rather than separation.

## Verdict and logical boundary

The search found no certified strict counterexample.  This statement is not
used to prove the theorem.  The theorem is supported independently by the
three-chart symbolic certificate.  Solver failure, timeout, finite grid
coverage, and non-hit remain evidence grade 4 with no implication.

The most useful red-team outcome was positive: attempts to force separation
repeatedly exposed the same four-count dominant equality face, motivating an
exact candidate that was then proved symbolically.  The computational trace
does not receive theorem or novelty credit.

