# Gate 1 — Theorem-Lineage Collision Audit for R6-P01

**Gate status:** `PASS — NO DIRECT OR ROUTINE-COMPOSITION COLLISION ESTABLISHED`  
**Residual collision risk:** high.  
**Credit:** none; a recorded non-hit is not novelty evidence.

## Corrected R6-P01 theorem fingerprint

After Gate 0, a collision must match all material fields:

| Field | R6-P01 residual target |
|---|---|
| ML problem | optimizer-dependent asymptotic prediction-risk exponent vs prefactor/crossover |
| native input | `(F,y)`, declared empirical spectral filter, schedule, ordinary held-out sample |
| operator | sample Gram filter coupled to population test/source geometry |
| risk object | noncommuting signed source/test bimeasure, not an eigenvalue-only scalar measure |
| asymptotic | proportional `n,N,D` plus preregistered growing `T_N`; compute claims additionally charge costs |
| theorem | matching exponent-change / prefactor-only / finite-window-crossover boundary |
| negative side | matching constructions and finite-window nonidentification |
| diagnostic | one native estimator with consistency/rate for the structural criterion |

Any claim that “preconditioning can improve/change a rate” is already covered by prior work and is not the residual contribution.

## Lineage-by-lineage field comparison

### L1 — fixed quadratic spectral asymptotics

Volkova et al., Bach, Velikanov–Yarotsky, and Kunstner–Bach establish that a weighted spectral measure plus an optimization filter yields power-law or exponential phases. Their Hessian/source basis is the diagonalizing basis of the fixed quadratic. This directly covers the commuting K1 transfer and makes it standard. It does not produce the random source/test bimeasure or its empirical deterministic equivalent.

**Collision:** component collision only.  
**Remaining nonstandard obligation:** derive the risk-relevant bimeasure limit before applying this machinery.

### L2 — spectral regularization and early stopping

Inverse-problem and kernel spectral-filter theory supplies source/capacity bias–variance rates, qualification, discrepancy stopping, and native residual rules. These results make much of the post-bridge optimization/statistical transfer standard under their assumed source operator. They do not identify the noncommuting empirical preconditioner/source object posited by R6-P01.

**Collision:** component collision; diagnostic ancestry is close.  
**Risk:** a proposed native diagnostic that is merely discrepancy/GCV under renamed notation would collide.

### L3 — random-feature deterministic equivalents

Mei–Montanari, Defilippis et al., Latourelle-Vigeant–Paquette, Atanasov et al., and Bordelon–Pehlevan jointly cover precise RFRR risk, structured covariates, source decay, several power-law regimes, exact SGD dynamics, and correlated random-feature resolvents. The closest deterministic-equivalent theorems are for ridge/fixed estimators or separately analyzed SGD dynamics; none inspected states the growing empirical power-filter bimeasure theorem at the low edge.

**Collision:** very close components, no exact theorem collision found.  
**Risk:** if a contour/resolvent substitution handles the growing filter uniformly with existing bounds, the residual becomes routine and must be killed.

### L4 — source alignment

Source/eigenvector alignment is a standard determinant of bias and test error. Amari et al. already show that the generalization ordering of preconditioners depends on noise, misspecification, and signal shape. Defilippis et al. derive rates under target decay. R6-P01 cannot claim alignment as a new controlling concept.

**Collision:** explanation-level collision; no matching boundary under the corrected empirical object.

### L5 — preconditioned generalization

Amari et al. provide exact asymptotic bias–variance formulas for overparameterized ridgeless regression under a general preconditioner and show faster population-risk decrease in an RKHS case. Yang proves a designed PGD/early-stopping method can achieve a sharper minimax sample exponent under spectral bias. These are direct ancestors for positive exponent change.

**Collision:** positive-half collision.  
**Residual:** necessity, prefactor/crossover regimes, same empirical `p_N(H_N)` access, joint width–time scaling, and fair compute are not supplied by the inspected theorems.

### L6 — anisotropic/bilinear resolvents

Knowles–Yin and Fan et al. make arbitrary-direction resolvent control an established random-matrix technique; Latourelle-Vigeant–Paquette build a correlated Dyson equation for RFRR test error. Noncommutativity alone is therefore not a contribution.

**Collision:** method-family collision.  
**Residual:** uniform hard-edge control for the growing-degree filter and source-weighted test bimeasure. This residual is plausible but unproved and may be technically larger than one bounded bridge.

### L7 — native risk estimation

Misiakiewicz–Saeed prove GCV concentration to the KRR test error over regularization. This supplies a strong native-data risk estimator but not a tail-index estimator for the Gate-0 bimeasure. Estimating a sequence of risks is not automatically identifying the source/test edge law or an asymptotic exponent.

**Collision:** no direct object collision.  
**Risk:** T4 is not source-backed merely by GCV and may be an independent breakthrough.

### L8 — current optimizer scaling

Ramani–Jain name and measure the exact phenomenon; Volkova et al. advocate shared exponents and prove a fixed-GD quadratic law; Wen and Qiu show opposite scale trends can arise from comparison/tuning protocols. This line establishes importance and makes finite-window/compute fairness mandatory.

**Collision:** phenomenon and motivation collision; no corrected matching theorem found.

## Mandatory source verdicts

### Ramani–Jain 2605.29387

Not a theorem collision. The central proposition is explicitly heuristic; the result is a finite-budget fitted slope. Full NG is a direct solve while GD and matrix-sign run `T=2000`, and the paper disclaims separation of convergence speed from finite-budget allocation. R6-P01 would be only a workshop rigorization unless it delivers the full corrected matching boundary and native identifiability.

### Volkova et al. 2602.07712

Not a direct collision. The empirical law imposes shared exponents with optimizer rescalings. Theorem 6.3/C.4 derives power/exponential phases for ordinary GD on a compact diagonalizable quadratic via a scalar weighted measure. It is the closest standard downstream theorem and eliminates novelty for K1/Tauberian transfer.

## Gate 1 verdict

No inspected primary theorem matches all corrected input, access, noncommuting object, joint limit, matching boundary, negative branch, and native-diagnostic fields. The composition audit separately finds that existing components stop exactly at the uniform hard-edge source/test bimeasure control; it is not certified as a routine corollary.

**Disposition:** `PASS GATE 1 WITH HIGH COLLISION PRESSURE`; proceed to Gate 2. The Program receives no novelty credit.

