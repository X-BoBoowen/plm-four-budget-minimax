# Frozen Equivalence Questions

Freeze time: `2026-08-11T20:59:51.7672337+08:00`  
Observation state: `UNOBSERVED`.

## Factor variational identity

1. For positive-definite scope operator `V`, does `B=V^{1/2}K` give the
   dimensionally correct factorization of `W V^{1/2}`?
2. Is the fixed-`W` infimum exactly
   `sqrt(2 mu lambda) ||W V^{1/2}||_*`, including its constant?
3. What finite-expert/rank condition is necessary and sufficient?
4. When is the infimum attained, and which orthogonal gauge, contrast-space
   rotation, permutation, or scaling freedoms remain?

## Singular operator

5. How do `range(V)` and `ker(V)` split task-active gate directions?
6. Is the induced object a norm, seminorm, quotient norm, or extended-valued
   gauge under a finite factor width?
7. Which pseudoinverse appears in the dual threshold, and what exact range
   condition makes the threshold finite?
8. Can the unconstrained infimum fail to be attained along blind directions?
9. Does the simplex bound change the singular global induced penalty while
   leaving the zero-onset calculation local?

## Simplex, rank, and contrast

10. Does the global induced trace-norm equality survive
    `u+K^T phi(x_j)>=0` for every representable `W`?
11. Is zero an interior point in every contrast direction needed for the T3
    necessity construction?
12. Does global sufficiency follow by comparing the constrained objective to
    its unconstrained convex relaxation?
13. Is T5 exactly a difference in factor-feasible radial/support geometry?
14. Does `K 1=0`, together with `A 1=0`, merely replace factor width `E` by
    the contrast width `E-1`?

## Zero solution and T3

15. What is the gradient of the profiled quadratic loss at `W=0`?
16. What is the Frobenius dual of `W -> ||W V^{1/2}||_*` in the nonsingular
    and singular cases?
17. Does its zero-subgradient condition reduce coefficient-for-coefficient to
    `lambda >= (2/mu) rho(C^T C,V)`?
18. Does strict convexity of the prediction matrix imply task-active
    strictness at equality?
19. Does a `q`-dimensional top generalized eigenspace combined with the
    `(E-1)`-dimensional expert contrast space yield onset multiplicity
    `q(E-1)` by standard factor geometry?

## Frozen verdict choices

- `T3 IS EXACTLY A STANDARD INDUCED-NUCLEAR-NORM ZERO-SOLUTION CONDITION`.
- `T3 STRICTLY EXCEEDS THAT CONDITION BECAUSE ...`.
- `EQUIVALENCE PARTIAL / UNRESOLVED`.

