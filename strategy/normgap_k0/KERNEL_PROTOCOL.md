# NORMGAP-K0 kernel protocol

## Freeze record

- Phase: `NORMGAP-K0 — BOUNDED-NORM HARDNESS FOR RANK-ONE NEGATIVE
  QUADRATIC DIFFUSION STEERING`.
- Definition/freeze time: `2026-08-12T17:53:13.8069004+08:00`.
- Scope: one source-derived, capped complexity kernel.  It may create at most
  a pre-Idea signal and cannot create an Idea, Program, experiment, paper, or
  successor.
- Prior state: TILTERR-K0 Terminal C is accepted and closed at zero credit.

## Exact input and access model

An encoded NP instance has bit size `N`.  For an explicit weighted instance
`w=(w_1,...,w_d)` and rational penalty `lambda>0`, define

`n_in=d+sum_i bitlen(w_i)+bitlen(lambda)+bitlen(1/epsilon)`.

The steering instance consists of:

1. dimension `D=poly(N)`;
2. a Borel base law `p_I` supported in `B_2(C)`, `C=poly(N)`;
3. a rank-one NSD matrix `A=-lambda u u^T` with a polynomial-byte
   description and the required positive target gate
   `||A||_2=lambda||u||_2^2=poly(N)`;
4. constant target accuracy `epsilon=1/4`, unless a grammar explicitly proves
   another fixed constant at least `1/poly(N)`;
5. the source exact-score interface: arbitrary `sigma in (0,1)` and
   `x in R^D` may be queried for `grad log(p_I)_sigma(x)`.

Complexity claims must separately state:

- the ideal exact-real/source-oracle model;
- a Turing refinement in which rational `(sigma,x)` and precision `k` request
  a rational answer within `2^{-k}`, charging the answer length and requiring
  time polynomial in `N,k`, and the query encoding length.

An NP reduction must simulate every sampler query in its claimed model.  It
may use polynomial-precision transcendental evaluation only after proving that
the sampler-to-decision gap tolerates the accumulated error.  Exact-real
answers are not silently free in a bit-complexity theorem.

The hardness target is specifically to exclude samplers with runtime
`poly(D,C,||A||_2,1/epsilon)`, and not merely runtime polynomial in the
encoding length `log ||A||_2`.

## Accuracy and sampler-to-decision gate

The primary metric is `W_2<=1/4`, matching source Theorem 4.1.  A positive
lower bound must give a polynomial-time event/rounding map, an exact geometric
margin converting Wasserstein error to a probability gap, and BPP success
probability after a stated number of calls.  TV may replace `W_2` only with a
complete native theorem and event gap.  Every input, oracle response, norm,
support radius, sample count, and arithmetic precision must be polynomial in
the original instance size.

## Construction grammars — frozen and sequential

### G1 — bounded-weight hypercube

`p=Unif({-1,1}^d)` and
`pi_u(x) proportional exp{-lambda(u^T x)^2}` with polynomially bounded
integer/rational data.  The positive branch is a complete bounded-norm NP
reduction.  The falsifier branch is a projection-state dynamic program for
partition functions and sequential conditional sampling in
`poly(d,U,log(1/epsilon))`, where `U=sum_i|u_i|`.

### G2 — three simultaneously frozen auxiliary candidates

No fourth candidate may be introduced.

- `G2-C1 — unary/copy product encoding`: polynomially many auxiliary
  Rademacher coordinates and polynomial integer coefficients attempt to encode
  several constraints in one scalar projection.  Base law remains a product
  law with factorized noised score.  Falsifier: DP over the scalar projection
  state and prove that bounded coefficients keep its range polynomial.
- `G2-C2 — polynomial finite mixture of product blocks`: a public mixture of
  at most `poly(N)` product Rademacher/finite-support components, with all
  component parameters explicit and easy to sum in the noised-score formula.
  Falsifier: componentwise projection DP plus polynomial mixture sampling;
  fatal if an exponential component set is needed.
- `G2-C3 — structured feasible-support/circuit-history base`: polynomially
  described auxiliary coordinates restrict support to locally consistent
  histories so a single scalar penalty tests a residual global constraint.
  Falsifier and first gate: exact noised-score evaluation must not require
  counting completions, an NP witness, a hidden posterior, or exponential
  mixture enumeration.  Any such requirement kills the candidate before a
  hardness gap is analyzed.

For all three: clean sampling, arbitrary-query score simulation, `C`, rank,
norm, constant distributional gap, and numerical precision are independent
fatal gates.

### G3 — exact-score query fallback

G3 is pre-registered as the final fallback and may run only after formal G1
and G2 obstruction certificates.  The sole frozen candidate is a hidden
rare-component family

`p_h=(1-rho)p_0+rho delta_{z_h}`

with polynomial support radius and a common polynomial-norm rank-one negative
penalty that suppresses the public component relative to the hidden
zero-penalty atom.  The attempted framework is Yao/minimax over `h`.

The audit must handle adaptive arbitrary real queries.  In the exact-real
model, any analytic nonzero response difference is visible and therefore
destroys an indistinguishability claim unless exact equality of transcripts is
proved.  In the finite-precision refinement, query precision and cost must be
charged and an output-distribution lower bound must follow.  A grid non-hit,
slow rejection sampler, or large family cardinality is not a lower bound.

## Main route and falsifier

- Unique main route: `H1 — bounded-norm NP hardness`.
- H2 is not the main route.  G3 remains only the pre-registered fallback
  grammar and cannot retroactively replace a failed H1 theorem.
- Fixed adversarial falsifier: try scalar sufficient statistics, dynamic
  programming, exact/sequential conditionals, rejection/importance sampling,
  and one-dimensional projection-state algorithms against every proposed hard
  family.

## Fatal gates

1. `||A||_2`, `C`, `D`, and `1/epsilon` are polynomial in the original input
   bit size.
2. Matrix bit length is never substituted for matrix norm.
3. Base clean sampling and arbitrary-query score simulation do not hide NP or
   #P computation.
4. Oracle precision/cost is compatible with the claimed machine model.
5. Rank is exactly one and the reward is NSD.
6. The single scalar constraint encodes every necessary NP constraint.
7. The YES/NO target laws have a proved constant event gap.
8. The selected metric yields that event gap through an exact margin.
9. The approximate sample can be decoded in polynomial time with BPP success.
10. A pseudo-polynomial algorithm in coefficient magnitude kills only the
    corresponding construction family, not the arbitrary-base problem.
11. A direct theorem collision kills the positive claim.
12. Positive significance requires closing the source norm caveat, not merely
    diagnosing it.

## Source budget

- Governing source: Moitra--Risteski--Rohatgi, COLT 2026, complete relevant
  proof and appendices.
- At most 12 additional primary full texts by
  `2026-08-12T23:59:59+08:00`.
- Required fronts: rank-one Ising, subset-sum/partition DP, Bruna--Han,
  Gupta et al., inverse-problem diffusion hardness, oracle lower bounds,
  reward-tilted sampling, and any post-source norm-gap closure.
- Abstracts and search non-hits cannot support theorem or novelty claims.

## Evidence labels

- `EXACT PROOF`
- `SOURCE THEOREM`
- `CERTIFIED FINITE`
- `CONDITIONAL`
- `HEURISTIC`
- `NOT PROVED`

## Terminals

Exactly one PI-specified Terminal A--E is legal.  A and B require a complete
arbitrary-base lower bound or algorithm respectively.  A hypercube DP, invalid
G2 oracle, or failed G3 transcript construction cannot receive positive
credit.  C/D/E retain 12%, zero active Idea/Program/paper, and authorize no
successor.

## Theorem-drift prohibitions

No approximate scores, PSD rewards, higher rank, practical guidance, fixed-
sampler-only lower bound, hidden-hard base oracle, new G2 candidate,
replacement construction, NORMGAP-K1, experiment, or paper.  No result-aware
change of main route, accuracy metric, norm target, or positive bar.

## Observation state and amendments

Observed before freeze: the PI prompt; previously read governing-source
metadata and portions of its exact-score paper during TILTERR-K0; the accepted
TILTERR terminal; and the four TILTERR authority hashes.  Not observed before
freeze: any NORMGAP-specific norm calculation, DP proof, new auxiliary
candidate result, query lower-bound conclusion, new collision result, or
terminal disposition.

After freeze, corrections are append-only amendments recording time, reason,
clause, and then-observed evidence.  They may not change the three grammars,
three G2 descriptions, H1, the falsifier, or the terminal bar.
