# Frozen Counterexample Protocol

Frozen before proof/code execution: 2026-08-11T20:14:49.2694710+08:00  
Observation state: formulation and theorem statements frozen; no enumerator or theorem-directed rational search run. Search non-hit has zero evidentiary value.

## 1. Grammar

- scope/domain count `m in {2,3,4}`;
- experts `E in {2,3}`;
- finite atoms per scope, with positive rational probabilities summing to one;
- rational `phi(x)` and `y(x)` matrices, centered exactly;
- source-native affine soft gates `u+K^T phi(x)` with exact simplex inequalities;
- rational `mu>0` and `lambda>=0`;
- selected squared soft-balance objective only;
- exact `Fraction`/SymPy arithmetic for identities, residuals, derivatives, roots, and objective comparisons.

A floating-point optimizer may suggest a witness but never certifies it. Solver failure, timeout, or non-hit is not mathematical infeasibility.

## 2. Predeclared tests before search implementation

1. known feasible scalar R5 instance;
2. known infeasible gate outside the simplex radius;
3. exact-versus-float agreement on rational moments and objectives;
4. residual output for centering, simplex, objective, normal equations, scope identity, generalized eigen threshold, and minimizer comparison;
5. a top-1-consistent hard-soft table with negative scope cross-covariance, verifying why F-B was rejected.

## 3. Attack targets and terminal interpretation

1. **Same `V` spectrum, different threshold.** Allowed to vary `M`; confirms `V` alone is insufficient. Same full pair `(M,V)` with different collapse threshold would kill T3.
2. **Same generalized eigenvalues, different global minimizers.** Seek identical moments but different feasible support geometry. A hit limits the post-threshold phase claim but need not kill T3.
3. **Higher-order reversal of local collapse prediction.** A hit at/above `lambda_c` kills T3. A difference among nonzero phases only limits completeness.
4. **Cross-expert coupling adds a phase.** Record exact hit; do not infer from non-hit.
5. **Scope refinement nonmonotonicity.** A hit for F-A kills T1/T6.
6. **Symmetric stationary but nonglobal.** Expected and required for `lambda<lambda_c`; at/above threshold kills T3.
7. **Scalar threshold failure.** Any legal exact mismatch kills T4 and the Program.

## 4. Pre-registered rational support pair for a theorem-directed test

The grammar permits comparing centered scalar supports with identical variance:

- family A: `phi=y in {-1,+1}` with weights `(1/2,1/2)`;
- family B: `phi=y in {-2,0,+2}` with weights `(1/8,3/4,1/8)`.

Both have `Sigma=V=M=1` when each atom is its own scope, but affine two-expert simplex feasibility gives `|t|<=1` versus `|t|<=1/2`. The program will test, not assume, whether a rational `(mu,lambda)` makes their exact global minimizers interior versus boundary.

## 5. Certification rule

A counterexample is certified only after independent certificates for probabilities, centering, gate feasibility, source-native objective, moment equality, stationary/global comparison, and the precise theorem assumption it attacks. Complete symbolic minimization on a closed interval is acceptable; a grid is not.
