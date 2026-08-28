# Proof Audit

## 1. Line-by-line implication audit

| Step | Obligation | Audit result |
|---|---|---|
| T1.1 | conditional mean is square-integrable | finite population, satisfied |
| T1.2 | cross term vanishes for unequal weights | follows from `E E[g|S]=Eg`; no uniformity used |
| T1.3 | refinement cross term vanishes | tower property under `sigma(S) subseteq sigma(T)` |
| T2.1 | ridge normal matrix invertible | `mu/2>0`; no pseudoinverse used |
| T2.2 | unconstrained ridge optimum respects `A1=0` | `K1=0` gives both `S_K1=0` and `B_K1=0` |
| T2.3 | trace dimensions/signs | checked by completing square and scalar substitution |
| T2.4 | Schur sign | direct joint quadratic minimization gives negative `(2/mu)M` |
| T3.1 | local inequality upgraded globally | exact resolvent `R^{-1} preceq c^{-1}I`, not Taylor |
| T3.2 | generalized quotient implies Loewner order | true with PSD matrices and declared kernel convention |
| T3.3 | rank-one direction obeys simplex tangent | `w perp 1`; small steps feasible since `u` is interior |
| T3.4 | singular `V` | task-active kernel direction yields infinite threshold; otherwise restrict to range |
| T3.5 | equality threshold | global inequality includes equality; task-active nonzero directions are strict by range argument |
| T3.6 | multiplicity | Kronecker product with `1^perp`; counts curvature modes only |
| T4 | exact old normalization | task, ridge, and balance terms separately recover frozen formula |
| T5 | same moments and global optimization | exact fractions and strict convex derivative certificate |
| T6 | refinement operator order | conditional-expectation Pythagoras on `phi` |

## 2. Independent algebraic derivations

1. Expert elimination was derived both from normal equations and completing the square.
2. Effective curvature was derived both from the matrix resolvent and the joint `(A,K)` Schur minimization.
3. The global bound was derived without differentiating the reduced objective.
4. T4 independently reduces every matrix term to the historical scalar formula.
5. Fraction-based tests evaluate B1, F-B's negative cross-covariance, singular generalized quotients, scalar thresholds, feasibility, and T5's two supports.

## 3. Boundary cases

- **Unequal domain weights:** explicitly used in the B1 exact test; no proof step assumes equality.
- **Nonuniform target:** cancels in T1 and is covered by an exact test.
- **`E=2,m=2`:** exactly recovers the old kernel.
- **`E>=3`:** the proof uses only the nonempty contrast space; onset multiplicity scales by `E-1`.
- **`V_S=0`:** if `M!=0`, threshold is infinite; if `M=0`, all gate directions are task/balance-invisible at the reduced optimum.
- **Repeated top generalized eigenvalue:** the theorem reports curvature multiplicity, not a selected eigenvector or branch.
- **`lambda=lambda_c`:** symmetry is global; task-active nonzero gates do not tie it.
- **`lambda=0`:** if `M!=0`, symmetry is unstable; the finite simplex polytope still supplies a global minimizer.
- **Simplex boundary:** irrelevant to infinitesimal necessity, crucial to T5's post-threshold global phase.

## 4. Assumption-use audit

- Finite support is used for small-step feasibility and exact scope aggregation.
- `Sigma` positive definite is used only for identifiability and strict equality analysis; the main weak global inequality survives after quotienting its kernel.
- Squared task loss and ridge are essential to the exact resolvent. Extending them is not labelled standard.
- Constant vector experts are a genuine but narrow MoE class. The theorem does not silently extend to input-dependent experts.
- Scope membership is used by the balancing aggregator, not given as a hidden label to the router.

## 5. Adversarial checks

1. **Local-to-global theft:** absent; T3 has a separate resolvent proof.
2. **Artificial objective:** F-A is an exact Euclidean phi-balancing member, but not the classic hard-soft LBL; this limitation is explicit.
3. **Pseudoinverse abuse:** none in expert elimination; `V^dagger` appears only after the range condition.
4. **Permutation/gauge zero modes:** common columns are fixed and permutations preserve the objective; invisible feature directions are quotiented.
5. **Full phase overclaim:** rejected by T5.
6. **Search non-hit as proof:** not used.
7. **Hard-routing implication:** explicitly withheld.

## 6. Proof status

`T1--T6: PROVED UNDER FROZEN A1--A12.`  
`Main hierarchy: PROVED AS A POPULATION, FINITE-SUPPORT, AFFINE-SOFT-GATE/CONSTANT-EXPERT RESULT; no stronger model is licensed.`
