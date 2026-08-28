# Assumption and Scope Audit for the Formal Program

Status: `M1 ADOPTED; NO ASSUMPTION EXPANSION IN F0`.

## Assumption ledger

| Assumption/interface | Category | Role | Materiality |
|---|---|---|---|
| PLM conditional-mean structure and target coefficient | statistical | defines the native problem | essential |
| Frozen bounded envelopes and coefficient range | statistical/technical | concentration, positivity, clipping | inherited; constants only within stated model |
| Treatment residual-variance/overlap lower bound | statistical | identification and denominator safety | essential and standard for the problem |
| Four public budgets `(a,s,b,t)` | statistical/interface | define approximation and stochastic class-pair constraints and public selector | substantive; known-budget result |
| All-radii/localized regularity | statistical | finite-sample black-box stochastic control | inherited from the source model |
| Fixed countable pointwise-dense measurable representation | pure measurability M1 | makes empirical suprema/optimizers and estimator Borel | formal narrowing, no rate improvement |
| Rational finite-dimensional enumeration and `tau_n` selection | algorithmic construction | realizes approximate O/R programs measurably | no truth or realized-error access |
| Near-best population approximants | proof only | comparisons in oracle inequalities | unavailable to learner; no algorithmic assumption |

## No theorem drift

M1 changes none of the definitions of `a,s,b,t`, the law `q+X`, the O/R
estimator's statistical information, or the K2 lower families. It introduces
no completeness, convexity, compactness, smoothness, star-shapedness, truth
oracle, generative access, or hidden realized-error selection.

## Common-class applicability

- Finite and parametric classes: directly M1.
- VC-type and empirical-process classes: covered when supplied through their
  standard pointwise measurable/separable version.
- RKHS classes: covered through a separable feature/kernel representation,
  subject to the same envelopes.
- Neural-network classes: covered for standard finite Borel parameterizations
  with bounded parameters/outputs and a countable dense parameter subset;
  exotic quotient or non-Borel codings are not claimed.

Thus M1 removes pathological encodings rather than an ML-relevant statistical
regime. Nevertheless it must appear in the main model because it narrows the
literal arbitrary-class quantifier.

## Known-budget limitation

The estimator uses declared upper budgets in routing and tuning. The minimax
statement remains scientifically meaningful as a class-indexed oracle law,
just as smoothness- or complexity-indexed minimax theorems do. It does not
establish an adaptive estimator when those indices are unknown. Any future
adaptive extension would require a separately authorized theorem and cannot
be implied by F0.

## Compute and access boundary

The formal estimator has a constructive Borel enumeration and no forbidden
population oracle. This establishes statistical existence and the stated
black-box interface, not a sharp polynomial runtime for arbitrary encoded
classes. The prospective contribution is a minimax characterization and
design principle, not a statistical--computational separation.

## Final assumption verdict

M1 is an explicit standard measurability/separability convention for the
intended ML classes. It is not equivalent to literal uncoded arbitrary sets,
and the theorem must not be phrased as though it were. Within its declared
scope, no assumption was added in F0 to improve the rate or rescue a failed
statistical implication.

