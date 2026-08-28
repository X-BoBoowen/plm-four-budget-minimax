# Source-exact open-problem audit

## Original question

Gu (COLT 2025), after Theorem 1 and equation (9), asks for the matching upper
and lower bounds of the structure-agnostic minimax risk
`m(n, delta_pi, delta_mu)`.  The source field is:

- `X` uniform on `[0,1]^d`;
- bounded nuisance classes, treatment, response and coefficient (bound 3);
- PLM treatment residual with conditional variance at least `1/3`;
- two public black-box classes summarized separately by approximation and
  stochastic/local-Rademacher budgets;
- an outer supremum over admissible nuisance classes, followed by the
  class-tailored estimator infimum and law supremum;
- `2n` observations;
- expected squared-error loss as printed in (8);
- lower order
  `q + [a+s^2][b+t^2]` and upper order
  `q + [a+s][b+t]`, leaving a nonmatching gap.

The source explicitly says that a tighter algorithm/analysis and new lower
function classes are needed.  This is the verified open-question statement;
broader claims about all PLMs or all semiparametric functionals are not in the
source.

## Candidate-C2 comparison

| Field | Gu 2025 | Candidate-C2 | Verdict |
|---|---|---|---|
| Target | PLM coefficient | statistical PLM coefficient | same core target |
| Nuisance summary | two approximation and two stochastic budgets | exact public upper budgets `(a,s,b,t)` | same four-way motivation, more explicit boundary convention |
| Outer minimax | outer class supremum, class-tailored estimator | `sup_Gamma inf_delta_Gamma sup_P` | same decision-theoretic orientation |
| Learner knowledge | potential tailored black-box models and fixed budgets | represented public pair and known budgets | known budgets/pair specificity are inherited, not new |
| Class access | abstract `H_n(delta)` over bounded classes | countably represented M1 public pairs | Candidate is a represented/access-restricted version |
| Covariates | uniform cube | standard-Borel public experiment; lower pairs are explicit | not literal identity |
| Variance | conditional variance lower bound | constant residual variance in a fixed strict-interior interval, plus a separate saturation stratum | Candidate is more restrictive in the interior and adds an envelope boundary theorem |
| Loss | expected squared error | expected absolute error | different minimax loss; rates are comparable only after separate proof, not by wording |
| Quantifiers in `n`/budgets | nonasymptotic display, but not Candidate's full boundary ledger | all `n`, zero faces and all budget cells | Candidate supplies global closure in its narrower field |
| Candidate rate | open gap | `q+AB+M+O+P` | new claimed match only in Candidate's field |

## Effect of 2026 sources

Gu--Yin--Cai--Fan Theorem A.1 moves the source problem substantially forward:
under a bounded, constant-variance, expected-L1 formulation with two tailored
learners and known budgets, it proves the lower order `q+AB+M` and a
nonmatching upper.  Gu's TAME Corollary 3.2 then gives the two-learner
two-branch upper that is constant-equivalent to Candidate-C2's displayed
four-budget rate after deterministic budget algebra.  Neither source provides
a matching two-learner lower containing `O` and `P`.

## Exact verdict

Candidate-C2 must **not** say that it literally or completely resolves Gu's
printed 2025 minimax problem.  The defensible statement is:

> Candidate-C2 resolves a bounded, fixed-variance, countably represented
> public-pair, expected-L1 version of the Gu/COLT four-budget PLM question,
> under known budgets and a class-pair-specific information-theoretic rule.

This is a meaningful residual of the open lineage, but the restrictions and
loss change must remain adjacent to any resolution language.
