# NORMGAP-K0 result

## Result summary

**EXACT PROOF — source norm diagnosis.** For the source PARTITION instance,

\[
 \|A_w\|_2=(d+5)\|w\|_2^2,
\]

which can be exponential in the binary input length even though the matrix has
a polynomial-length encoding.  The `W_2` rounding margin is one and is
independent of weight magnitude; the constant mass gap survives bounded norm
if coefficients are bounded.

**EXACT PROOF — G1 obstruction.** The bounded-integer cube target has an
`O(dU)` projection-state count/message DP and prescribed-accuracy sequential
sampler.  Thus the direct PARTITION family cannot establish the desired
polynomial-norm hardness.

**FORMAL CANDIDATE OBSTRUCTIONS — G2/G3.** The two explicit product/mixture
auxiliary candidates remain projection-DP tractable; the circuit-history base
fails legal score simulation.  The frozen rare-component query family cannot
hide an atom that a polynomial-energy tilt amplifies to constant mass, because
its first-moment score signal is visible with polynomial precision.

## What is not proved

- no polynomial-norm hardness theorem for arbitrary score-oracle bases;
- no universal `poly(d,C,||A||,1/epsilon)` steering algorithm;
- no exact-score query lower bound;
- no claim that every structured base or every rare-component family is easy;
- no novelty, Idea, Program, or paper result.

## Exact failure point

The main H1 route needs a base family satisfying two properties at once:

1. a polynomial-norm single scalar quadratic residual creates a constant
   decision gap; and
2. clean sampling plus arbitrary-query noised-score evaluation remain
   polynomial without solving the encoded hard problem.

G1 loses hardness under bounded coefficient magnitude.  G2 either retains the
same scalar DP or violates property 2.  G3's public/rare mixture leaks at the
precision forced by the constant-mass requirement.  No frozen grammar crosses
this conjunction.

## Single terminal

`NORMGAP-K0 PARK WITHOUT CREDIT — SOURCE REDUCTION BARRIER IDENTIFIED BUT NORM GAP UNRESOLVED`

Formal progress remains:

`12% — NO ACTIVE IDEA; AUDITED MATHEMATICAL ASSETS PRESERVED`

Active Object, candidate, pre-Idea, probe, kernel, theorem program, proof
expansion, experiment, Idea, Program, abstract, and paper counts are all zero.
No NORMGAP-K1, replacement grammar, approximate-score successor, higher-rank
extension, experiment, or paper is authorized.

