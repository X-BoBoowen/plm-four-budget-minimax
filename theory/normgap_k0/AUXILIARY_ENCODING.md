# G2 auxiliary-coordinate audit

## Entry condition

G2 was executed because G1 produced no bounded-norm NP-hardness theorem.  The
three descriptions below were frozen simultaneously.  No replacement candidate
was generated after seeing a failure.

## Universal score identity used by the gate

For source noising `Y=a_sigma X+sigma G`, Tweedie's identity gives

\[
 \nabla\log p_\sigma(y)
 ={a_\sigma\,\mathbb E[X\mid Y=y]-y\over\sigma^2}.
\]

Thus easy clean sampling does not imply easy arbitrary-query score evaluation:
the latter requires a posterior mean over all latent clean states.

## G2-C1 — unary/copy product encoding

Take polynomially many independent finite coordinates and polynomially bounded
integer projection coefficients.  Product structure makes the noised score a
coordinatewise finite Gaussian-mixture formula, clean sampling is immediate,
and `C=poly(N)`.

The fixed falsifier is decisive.  The projected statistic is an integer in a
polynomial interval.  The exact recurrence in
`HYPERCUBE_DP_OR_HARDNESS.md` extends verbatim to nonidentical finite coordinate
alphabets by convolving their projection-value tables.  Partition functions
and sequential conditionals are therefore polynomial-time.

Copies do not repair the issue.  Under a product base their signs are
independent, so they do not represent one original decision variable.  Making
all copies agree introduces multiple equality constraints.  One rank-one
penalty supplies only the single residual `u^T x`; positional packing either
creates an exponential projection range/norm or an exponentially small
minimum residual that polynomial norm cannot amplify to a constant gap.

**Disposition:** `FAILED G2-C1 — PROJECTION-STATE DP / COPY CONSISTENCY GATE`.

## G2-C2 — polynomial finite mixture of product blocks

Let

\[
 p=\sum_{j=1}^M\alpha_jp_j,\qquad M=\operatorname{poly}(N),
\]

where each `p_j` is an explicit product finite-support law.  Its score is

\[
 s_\sigma^p(y)=
 {\sum_j\alpha_j(p_j)_\sigma(y)s_\sigma^{p_j}(y)
  \over\sum_j\alpha_j(p_j)_\sigma(y)},
\]

so the oracle is legal only when all `M` component densities and scores can be
evaluated to the requested precision.

For bounded integer projection ranges, compute each tilted component's
partition function `Z_j` and sequential sampler by the same DP.  Then select a
component with probability proportional to `alpha_j Z_j` and sample inside
that component.  The accumulated error remains polynomially controllable over
`M=poly(N)` components.

An exponential component family would remove this algorithm but violates the
frozen public-mixture/oracle gate: evaluating the score already needs the same
exponential sum.  Hiding a hard component posterior is not a legal reduction.

**Disposition:** `FAILED G2-C2 — COMPONENTWISE DP; EXPONENTIAL MIXTURE IS FATAL`.

## G2-C3 — structured feasible-support/circuit-history base

A natural attempted base samples an easy random seed `z` and outputs the seed
plus a deterministic circuit history `H(z)`.  Clean sampling and polynomial
support radius can be easy.  But at a noised query `y`, the score requires

\[
 \mathbb E[(z,H(z))\mid
 a_\sigma(z,H(z))+\sigma G=y].
\]

For a general circuit this is a weighted sum over exponentially many seeds.
No polynomial algorithm for this posterior mean was supplied; computing it can
encode counting completions or inversion of the very circuit used to claim
hardness.  Treating this quantity as a free score oracle would place the hard
computation inside the reduction's input interface.

Restricting the history graph until exact posterior inference is tractable does
not itself yield the missing NP-hard scalar constraint.  Hence this candidate
fails at the pre-registered oracle gate, before any target-mass calculation.
This is a candidate-level failure, not a theorem that every structured support
has a hard score.

**Disposition:** `FAILED G2-C3 — NO LEGAL ARBITRARY-QUERY SCORE SIMULATOR`.

## Gate table

| gate | C1 | C2 | C3 |
|---|---|---|---|
| polynomial description / clean sample | pass | pass | pass for explicit circuit |
| arbitrary-query score | pass | pass only for polynomial `M` | **fail** |
| polynomial support radius | pass | pass | pass |
| rank-one NSD / polynomial norm | pass | pass | syntactically pass |
| all constraints in one scalar | **fail or DP** | **fail or DP** | not reached |
| constant target gap | no hard family | no hard family | not reached |
| falsifier | projection DP | component DP | hidden posterior |

No G2 candidate produced a sampler-to-decision reduction.

