# ALS-HADAMARD-K1 assumption audit

| Assumption | Used for | Status / limitation |
|---|---|---|
| orthogonal diagonal target | coordinate separation and exact residual orthogonality | frozen proxy only; no random-tensor transfer |
| `b=4^m` Walsh characters | closure under pointwise product and rational `b=4` audit | essential to this construction |
| fixed `L | b` | `k=Theta(r log r)` sequence | exact limit constants are dyadic on an infinite `4^m` sequence |
| disjoint size-`b` support blocks | Gram diagonality and tangent exhaustion | essential; not generic |
| zero missing-half factor rows | constant positive loss and residual-Hessian cancellation | essential; no noisy-support claim |
| unregularized `P->Q->R` unique solves | fixedness and Jacobian | exact frozen algorithm; pseudoinverse/regularization prohibited |
| balanced Walsh scaling | explicit Gram eigenvalues and factor norms | CP scaling directions remain in the fixed manifold |
| local Frobenius perturbations | domain and linear stability | no random-init mass or invariant-ball claim |
| sequential-Gram open set `U_seq` | differentiability of the complete `P->Q->R` sweep | explicit by three successive singular-value inequalities; no dimension-uniform Euclidean radius or forward invariance |

No assumption was added after observing an adverse Gate-A, collision, or
stability result. The constant-menu qualification narrows an overbroad reading
of the frozen arithmetic; it does not alter the construction or its
`Theta(r log r)` identity.
