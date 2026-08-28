# Authoritative question transcripts

Freeze time: `2026-08-12T16:06:52.2592160+08:00`.

This document is a mathematical reconstruction, not a claim of novelty. It uses
short labels and paraphrases rather than reproducing copyrighted source text.

## LB1 — piecewise-Lipschitz transition-boundary dispersion

### 1. Exact source model

Let `Theta` be a compact subset of `R^p`. On rounds `t=1,...,T`, an
adversarial or smoothed data-generating process produces a utility
`u_t:Theta->[0,H]`. The learner chooses `theta_t`. Each `u_t` is piecewise
`L`-Lipschitz, and its discontinuity set is contained in a finite union of zero
sets `Z(phi_{t,j})={theta: phi_{t,j}(theta)=0}`.

The source's canonical static full-information interface reveals the complete
utility function after the choice. The target regret is against the best fixed
`theta` in hindsight. Application-specific algorithm-configuration instances
induce the random coefficients or instance parameters defining each boundary.

### 2. Dispersion quantifiers and parameters

A sequence is `beta`-dispersed when, for every `T` and every
`rho >= T^{-beta}`, the expected maximum over Euclidean balls
`B(theta,rho)` of the number of utilities that fail to be Lipschitz on the ball
is `tilde O(rho T)`. The source framework then gives expected regret
`tilde O(T^{1-beta})`; the canonical `beta=1/2` regime gives square-root regret.

Parameters include ambient hyperparameter dimension `p`, boundary count,
polynomial degree or Pfaffian format, density/smoothness constants for random
instance parameters, the radius `rho`, Lipschitz constant `L`, range `H`, and
time horizon `T`.

### 3. Known source bounds

- The invited source describes the standard reduction from local boundary
  anti-concentration to dispersion and then regret.
- For multivariate hyperparameters it records a known axis-aligned-path
  conversion from one-dimensional estimates, at the price of an `O(p)` factor.
  Therefore mere extension from an interval to `R^p`, or reproduction of that
  conversion, is not an open-problem solution.
- In the one-dimensional monic-polynomial setting, an earlier joint-density
  argument gives a degree- and support-dependent local root bound.
- Wang–Miao–Hu–Liu (2026) give an exact one-dimensional coefficient-body
  projective-incidence formula for nonvanishing feature curves, a cube comparison,
  and a sharp characterization for monic polynomial roots through densities of
  ordered-root pushforwards; common zeros yield an infinite constant. They also
  complete the one-dimensional transition-to-regret chain for their applications.

### 4. Questions explicitly posed by the invited source

The source explicitly asks two one-dimensional questions:

1. For a monic random polynomial with coefficient law supported on a bounded
   box, characterize when the normalized local probability that a real root lies
   in an interval is finite or polynomial in the natural parameters.
2. For a one-dimensional Pfaffian boundary vector with random coefficients,
   find a normalization/condition quantity ensuring a finite analogous local
   root constant; normalized Lipschitz control of the projective feature map is
   suggested as a possible sufficient mechanism.

Those one-dimensional questions are not eligible L0 targets because the specified
2026 paper claims theorem-level answers. LB1 is eligible only if the live-status
audit identifies a high-dimensional residual that is both inside this boundary-
dispersion problem system and not already covered by the known `O(p)` conversion
or another theorem.

### 5. Complete-resolution bar for an eligible high-dimensional residual

A complete LB1 resolution would state necessary and sufficient geometric and
distributional conditions for the local ball-hitting law

`Pr[Z(g_xi) intersects B(x,r)]`

over the source-native random boundary family, with explicit dimension, degree,
degeneracy and adaptivity quantifiers, and would propagate the result to the
source dispersion and regret guarantee.

### 6. Source-recognizable meaningful partial bar

A meaningful partial must include all of:

- an exact, live, source-derived high-dimensional residual;
- a sharp or nonstandard theorem for a natural boundary family, not the known
  axis-path argument;
- an explicit necessity result, matching lower bound, or counterexample showing
  why a tempting dimension-free statement fails;
- the full implication from the local law to dispersion;
- one real algorithm-configuration application, or a documented proof that this
  application lift is the single remaining central bridge.

### 7. Routine or ineligible results

Routine special cases include a direct Kac–Rice/coarea/Crofton/tube-formula
substitution, a smooth transverse hyperplane calculation, a dimension change
without a new quantifier, a bound that cannot be accumulated under the source's
dependence model, or any theorem unrelated to algorithm-configuration transition
boundaries. Search non-hit is not evidence that a high-dimensional residual exists.

### 8. Native ICLR connection

The connection is data-driven algorithm design: stability of hyperparameter
optimization for discontinuous performance landscapes and regret guarantees for
online algorithm configuration. A geometry theorem without this consequence does
not meet the frozen LB1 paper floor.

## LB2 — quantitative private versus non-private PAC learning

### 1. Exact source model and interface

Let `C` be a finite subset of `{0,1}^X`. Data are i.i.d. labeled examples from an
unknown distribution realizable by a member of `C`. A central learner sees only
the sample and the public specification of `C` and `X`; it has no distribution,
target-concept, membership-query, equivalence-query, online mistake, or hidden
oracle access. Improper output is allowed unless a subtheorem explicitly imposes
properness.

The learner must be `(epsilon,delta)`-differentially private and, with probability
at least `1-beta`, return a hypothesis of population error at most `alpha`.
Sample complexity is information-theoretic; runtime is a separate quantity and
cannot be charged as samples.

### 2. Quantifiers and regime

The main quantitative object is

`n_DP(C; alpha,beta,epsilon,delta)`

uniform over every domain distribution and every target `c in C`. The source
focuses on approximate central DP, standard constant-accuracy/constant-success
comparisons, and sufficiently small `delta`; a valid theorem must nevertheless
state all five parameters. Switching after observation to pure DP, agnostic
learning, local DP, proper learning, or distribution-dependent learning is
forbidden.

### 3. Known upper and lower bounds

- Non-private realizable PAC sample complexity is controlled by `VC(C)` up to the
  standard accuracy/confidence dependence.
- Finite classes admit a generic private upper bound of order `log |C|` in the
  constant-parameter comparison (with the usual parameter factors restored).
- Approximate-private learnability is qualitatively equivalent to finite
  Littlestone dimension; this does not answer the quantitative problem.
- The source records a generic lower bound involving
  `VC(C) + log* Ldim(C)` and a generic upper bound given by the better of the
  finite-class `log|C|` method and a polynomial-in-Littlestone-dimension learner
  (then-current exponent five, modulo logarithmic and privacy/accuracy factors).
- Thresholds, point functions, rectangles, halfspaces, and VC-one classes already
  exhibit special quantitative behavior and cannot be relabeled as a solution.

### 4. Questions explicitly posed by the source

1. Characterize finite-class approximate-DP sample complexity quantitatively,
   perhaps through `VC`, Littlestone dimension, or a genuinely new combinatorial
   quantity. Even a generic bound polynomial in `VC` and `log* Ldim` (or
   `log Ldim`) would be a major intermediate result.
2. Determine whether there is a sequence of finite classes `C_k`, with
   `|C_k| -> infinity` and `log |C_k|` superpolynomial in `VC(C_k)`, whose
   approximate-DP sample complexity is `Omega(log |C_k|)` in a fixed legitimate
   privacy/accuracy regime. A quantitatively weaker family can be meaningful only
   if its lower bound is demonstrably closer to `log|C|` than to `VC` on a
   logarithmic or iterated-logarithmic scale recognized by the source.

### 5. Frozen knockout fork

The primary L0 fork is the **lower-bound fork** for Question 2. The target regime
is realizable central approximate DP, improper learning allowed,
`alpha=1/16`, `beta=1/16`, `epsilon=1`, and
`delta <= 1/(100 n^2)` where `n` is the asserted sample lower bound. A candidate
family must have explicitly computed `VC(C_m)` and `|C_m|` and must prove a true
DP sample lower bound rather than importing an online lower bound.

### 6. Complete-resolution bar

A complete resolution gives an explicit sequence with the source's cardinality/
VC separation and a valid `Omega(log|C|)` approximate-DP sample lower bound, or
rules out such a sequence by a generic upper bound asymptotically smaller than
`log|C|` under the same input and privacy model.

### 7. Source-recognizable meaningful partial bar

A meaningful lower-bound partial must give a nontrivial finite class family and
a fully quantified packing, fingerprinting, representation, or communication
reduction whose sample lower bound improves the source frontier beyond the known
`VC + log* Ldim` scale. It must also supply a near-matching opposite-side bound,
or establish that this upper bound is the only remaining central bridge.

### 8. Routine or ineligible results

Ineligible outcomes include another threshold or point-function calculation,
pure-DP-only hardness, a bound caused by properness, a class whose VC/cardinality
calculation defeats the separation, a computational hardness statement, a mere
restatement of Littlestone or probabilistic representation dimension, or a toy
family that does not move the generic source frontier.

### 9. Native ICLR connection

The question asks whether privacy fundamentally changes the data requirements of
classification and which combinatorial structure predicts the cost. A valid
answer directly affects private-learning theory and the design of private
learners; a cardinality curiosity without this comparison is below the floor.

