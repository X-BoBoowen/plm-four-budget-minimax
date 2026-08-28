# Formal M1 Model for the PLM Four-Budget Program

Status: `FORMAL PROGRAM MODEL — VALIDATED THEOREM SCOPE`.

## Statistical experiment

The experiment, loss, envelopes, overlap/residual-variance lower bound,
all-radii regularity, and minimax order are exactly those frozen in the
Appendix-A.1/K2/R3 authority. A public pair of outcome and propensity
black-box classes is fixed before data. The adversary then chooses a legal
partially linear law and nuisance truths satisfying the declared class-pair
budgets. An estimator is fixed before the adversarial distribution, and risk
is expected absolute error for the target coefficient.

The four statistical budgets are:

- `a`: population L2 approximation radius of the outcome truth by its public
  black-box class;
- `s`: declared all-radii stochastic/localized-complexity budget for that
  outcome class;
- `b`: population L2 approximation radius of the propensity truth by its
  public black-box class;
- `t`: the corresponding propensity stochastic/localized-complexity budget.

They are public upper bounds in the class-pair experiment, not realized
post-data errors and not unknown oracle outputs.

## M1 measurability convention

Every public class is supplied as part of the instance with a fixed countable
sequence `(g_j)_{j>=1}` satisfying:

1. each evaluation `(z,j) -> g_j(z)` is measurable;
2. the sequence is pointwise dense in the declared full class;
3. the frozen bounded envelope and regularity conditions hold for the full
   class and representation;
4. empirical losses and represented empirical suprema are countable
   suprema/infima of Borel functions;
5. first-within-tolerance selections are used rather than assuming an
   attained infimum.

Pointwise convergence together with the frozen envelope gives dominated
convergence, so the population approximation infimum over the representation
equals that over the declared class. On a finite sample, pointwise density
also preserves the empirical losses and the bounded difference-class
suprema used by the proof.

For the initial fits, the first enumerated element within
`tau_n=n^-12` of the countable infimum is selected. The joint scalar
coefficient is enumerated over `Q intersect [-3,3]`. For the O and R
finite-dimensional programs, rational parameterizations are objective-dense
because the bounded adversarial suprema are finite convex functions and
therefore continuous on the relevant finite-dimensional space; the quadratic
part is coercive. The resulting initial fits, branch solutions, selector,
fallback, clipping, and final estimator are ordinary Borel sample functions.

## Four logically separate layers

| Layer | Content | What it does not assert |
|---|---|---|
| Statistical/learning assumptions | PLM law, envelopes, variance/overlap, four budgets, all-radii complexity | No measurability shortcut or optimizer oracle |
| Pure measurability convention | Fixed countable pointwise-dense measurable representation and Borel first-within-tolerance selection | No smoothness, convexity, compactness, star-shapedness, or improved rate |
| Algorithm access | Data, features/classes through their public representations, public budgets, rational finite-dimensional optimization, fixed O/R rule | No realized nuisance error, truth, or post-data comparison with beta |
| Proof-only objects | Near-best population approximants and conditional decompositions | They are not inputs to the learner |

## Scope in ordinary ML classes

M1 does not materially change the intended applicability for finite
dictionaries, finite-dimensional parametric classes, standard separable VC
subgraph classes, separable RKHS balls, or bounded neural-network classes with
a standard finite-parameter Borel coding and a countable dense parameter
subset. Each still has exactly the same four statistical budgets; M1 adds no
new approximation or stochastic term. A particular class must, as always,
satisfy the frozen envelope and regularity assumptions.

All K2 hard families are finite Walsh dictionaries, hence are M1. Their
budget certificates, chi-square calculations, target separation, and lower
rates are unchanged.

## Exact formal boundary

M1 is not claimed equivalent to a literal arbitrary nonseparable set-valued
collection with no standard coding. Outer probability can make a supremum
auditable but cannot manufacture a Borel estimator; universal measurable
selection would require a standard-Borel action space and an analytic graph,
neither of which follows from an uncoded set. Such collections are not a
scientifically useful target for a theorem about implementable black-box ML
classes, but excluding them is still a real formal restriction and is stated
in the main model rather than hidden in an appendix.

## Paper-facing one-sentence convention

> Each public nuisance class is supplied with a fixed countable
> pointwise-dense measurable representation, a standard separability
> convention that makes all approximate empirical optimizers Borel without
> changing the four statistical budgets or the finite lower-bound instances.

This sentence is a future wording recommendation, not manuscript text or an
authorization to begin writing.

