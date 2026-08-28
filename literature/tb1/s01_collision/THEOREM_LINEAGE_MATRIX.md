# TB1-S01-C0 Theorem-Lineage Matrix

**Frozen comparison target (OURS):** source Algorithm 1, Assumptions 1--3,
Theorem 4.1, with only the exponent text changed from `rho<2` to `rho=2`.
The matrix compares theorem statements; shared vocabulary is not inclusion.

## Compact verdict matrix

| ID | Primary theorem | Smoothness / exponent | Optimizer and oracle | Main conclusion | Covers frozen `rho=2`? | Relation / collision |
|---|---|---|---|---|---|---|
| M01 | Li--Rakhlin--Jadbabaie, Thm. 4.1 | Global Euclidean Hessian `L0+Lrho||g||^rho`, `rho<2` | Bias-corrected source Adam; conditionally centered a.s.-bounded noise | W.h.p. trajectory cap and average squared-gradient `<=epsilon^2`, `O(epsilon^-4)` | **NO** | Source baseline; its parameter formula is undefined at 2. |
| M02 | Li--Qian--Tian--Rakhlin--Jadbabaie, Thms. 5.2--5.4 | Same polynomial `ell` class; Thm. 5.4 sets `rho=2` | Constant-step GD; SGD only by deterministic reduction for lower bound | At 2, GD may fail to reach 1-stationarity or require exponential time | **NO** for Adam | Objective class equivalent; optimizer/conclusion different; **adjacent**. |
| M03 | Hong--Lin, Thm. 4.1 / formal appendix result | Local first-order `(L0,Lq)`, `q in [0,2)` | Full-correction Adam; affine sub-Gaussian noise; horizon-tuned parameters | W.h.p. average squared gradient, near `T^-1/2` | **NO** | Strictly subcritical exponent and different oracle/update details; **adjacent**. |
| M04 | Zhang--Zhou--Zou, Thm. 4 | Global coordinatewise `(L0,L1)` gradient difference | Uncorrected Adam, positive `v0`, affine coordinate noise | Expected average gradient norm `O(epsilon)`, `T=O(epsilon^-4)` | **NO** | Linear coordinate growth is a smaller class and the theorem is in expectation; **adjacent**. |
| M05 | Xie--Mohamadi--Li, Thms. 3.2, 3.5, 3.11 | Global constant smoothness in `ell_infinity`/block norms | SignGD, RMSProp, blockwise Adam; coordinate-noise assumptions | Expected `ell_1`/block stationarity rates | **NO** | Bounded norm-smooth class plus different optimizer cases; **adjacent**. |
| M06 | Oikonomidis--Quan--Laude--Patrinos, Thm. 3.2 | Anisotropic smoothness relative to a chosen Legendre reference | Deterministic memoryless nonlinear preconditioned gradient | Nonconvex stationarity measure `O(1/K)` | **NO** | Adam recovered only for both decay rates zero; **adjacent**. |
| M07 | Yang--Tripp--Sun--Zou--Zhou, Thms. 1--2 | Global first-order `L0+L1||g||^alpha`, `alpha in [0,1]` | AN-GD or two-independent-sample IAN-SGD with clipping | Deterministic / stochastic generalized-smooth rates | **NO** | Exponent at most 1 and optimizer/access changed; **adjacent**. |
| M08 | Vaswani--Sun--Babanezhad, Thm. 4 | `||H||_{p->q}<=H0+H1 f`, plus nonnegativity and global Łojasiewicz domination | Deterministic diagonal Adam, no stochastic oracle theorem | Function-value convergence with rates depending on Łojasiewicz exponent | **CONDITIONAL only under extra structure** | Not a theorem for the frozen class; **adjacent**. |
| M09 | Wang--Zhang--Meng--Sun--Ma--Chen, main Adam theorem | `(L0,L1)` non-uniform smoothness | Modified Adam with scalar second moment `nu_t` and stochastic oracle | Expected stationarity/separation from SGDM | **NO** | Linear growth and non-source preconditioner; **adjacent**. |
| M10 | Wang et al., KDD 2024, Thm. 4.1 | Componentwise finite-sum `(L0,L1)` local smoothness | Random-reshuffling Adam with epochwise diminishing learning rate | Trajectory-wise convergence / adaptivity statement | **NO** | Without-replacement finite-sum interface and exponent 1; **adjacent**. |
| M11 | Zhang--He--Sra--Jadbabaie, Thms. 3--8 | Global Euclidean Hessian `L0+L1||g||` | GD, clipped GD, SGD variants | Upper/lower rates explaining clipping | **NO** | Backward definition ancestor, no Adam critical theorem; **adjacent**. |

## Field-complete comparison notes

### M01 — Controlling source

- **Definition/quantifiers:** almost-everywhere Euclidean operator-Hessian
  bound on an open domain; global, dimension-free statement; `rho<2`.
- **Objective/noise:** differentiable, closed, lower bounded; conditionally
  centered, a.s.-bounded Euclidean gradient noise.
- **Optimizer:** zero-initialized first/second moments, bias correction,
  coordinatewise denominator `sqrt(vhat_t)+lambda`; fixed parameters chosen
  from `epsilon,delta` and problem constants.
- **Knowledge:** explicit `G` depends on `Delta_1,L0,Lrho,sigma,lambda`, not a
  realized trajectory maximum.
- **Critical status:** the smoothness formula accepts 2, but the theorem's
  `G` predicate contains `1/(2-rho)` and does not.

### M02 — Exact GD/SGD critical source

- **Definition:** Definition 1 / Definition 3 uses the same Euclidean
  almost-everywhere Hessian class `ell(u)=L0+Lrho u^rho`, with the same closed
  open-domain and lower-bound assumptions.
- **Theorems:** 5.2 (GD) and 5.3 (SGD) require subquadratic `ell`; Theorem 5.4
  states that for `L2 Delta0>=10`, every constant GD step admits a
  `(2,L0,L2)` instance on which reaching a 1-stationary point fails or needs
  at least `exp(L2 Delta0/8)/6` steps.  Deterministic SGD reduction inherits
  that lower bound.
- **Why not collision:** no Adam momentum, coordinatewise second moment,
  denominator stabilizer, bias correction, or source high-probability
  conclusion appears.  It establishes the criticality of the objective class,
  not the frozen Adam boundary.

### M03 — Hong--Lin

- **Definition:** Eq. (8), for `||x-y||<=1/Lq`,
  `||grad f(y)-grad f(x)|| <= (L0+Lq||grad f(x)||^q)||x-y||`, `q<2`.
- **Norm/dimension:** Euclidean, with explicit dimension factors in parts of
  the Adam analysis.
- **Oracle:** unbiased oracle with exponential affine-noise control allowing
  gradient power `p<4`.
- **Optimizer/parameters:** full-correction Adam, `beta2=1-c/T`, learning rate
  and denominator epsilon proportional to `sqrt(1-beta2)`; not the source
  theorem's fixed `G` parameterization.
- **Conclusion:** high-probability average squared-gradient rate.  The formal
  generalized-smooth constants contain `1/(2-q)`; `q=2` remains excluded.

### M04 — Zhang--Zhou--Zou

- **Definition:** for every `x,y,i`,
  `|partial_i f(x)-partial_i f(y)| <= (L0/sqrt(d)+L1|partial_i f(x)|)||x-y||_2`.
- **Oracle:** unbiased with coordinatewise affine second moments/noise.
- **Optimizer:** `m_t=beta1 m_{t-1}+(1-beta1)g_t`,
  `v_t=beta2 v_{t-1}+(1-beta2)g_t^2`, positive `v0`, no bias correction,
  denominator `sqrt(v_t+zeta)` in the inspected version.
- **Conclusion:** Theorem 4 chooses `1-beta2=O(epsilon^2)`,
  `eta=O(epsilon^2)`, `T=O(epsilon^-4)` and bounds an expected average
  gradient norm.  This neither includes quadratic operator growth nor matches
  source high-probability semantics.

### M05 — Xie--Mohamadi--Li

- **Definition:** constant `H`-smoothness with respect to a norm:
  `||grad L(x)-grad L(y)||_* <= H||x-y||`; the Adam geometry is
  `ell_infinity` with `ell_1` dual gradient measure and block extensions.
- **Oracle/optimizer:** bounded coordinate/block variance.  The cleanest
  results are SignGD (`beta1=beta2=0`) and RMSProp (`beta1=0`); the blockwise
  theorem includes broader partitions. Algorithm 1 has no bias correction.
- **Conclusion:** expected `ell_1`/block stationarity.  Norm equivalence in
  finite dimension converts this to a bounded-Hessian class with dimension
  constants, not to all `rho=2` objectives.

### M06 — Oikonomidis et al.

- **Definition:** `(L,Lbar)` anisotropic smoothness relative to a fixed
  Legendre reference function; the controlling object is a relative/dual
  geometry, not a scalar Hessian-versus-gradient exponent.
- **Optimizer:** deterministic `x_{k+1}=x_k-gamma grad phi^*(lambda grad
  f(x_k))`.  Example 1.6 coincides with Adam only when both exponential decay
  rates are zero, so no memory or stochastic second-moment recursion remains.
- **Conclusion:** Theorem 3.2 bounds a reference-function stationarity
  measure.  The assumptions are incomparable with the frozen Euclidean
  `rho=2` class for a fixed reference.

### M07 — Yang et al.

- **Definition:** a global first-order difference bound with
  `alpha in [0,1]`; its symbol `rho` elsewhere denotes a generalized PL
  exponent and must not be confused with source `rho`.
- **Optimizer/access:** AN-GD normalizes an exact gradient; IAN-SGD uses two
  independent samples and clipping in the normalizer.
- **Conclusion:** generalized-smooth convergence results for these algorithms,
  not a source-Adam theorem.  Both exponent and native access differ.

### M08 — Vaswani et al.

- **Definition:** nonnegative twice-differentiable `f` with
  `||H f(theta)||_{p->q}<=H0+H1 f(theta)` and a separate global
  `||grad f||_q >= mu [f-f_*]^tau` condition for Theorem 4.
- **Optimizer:** deterministic Adam with diagonal EMA moments and
  `beta1<=beta2`; no stochastic-noise theorem matching Assumption 3.
- **Conclusion:** function-value rates, including phase-dependent rates near
  `H0/H1`, not average squared-gradient stationarity under mere lower
  boundedness.
- **Inclusion:** the extra curvature-in-value and Łojasiewicz assumptions may
  select critical examples, but they do not contain the entire frozen class.

### M09--M11 — Other direct lineage checks

- **M09:** Wang et al. `2403.15146` uses a scalar `nu_t` based on
  `||g_t||^2`, not source coordinatewise `v_t`, under `(L0,L1)` smoothness.
- **M10:** KDD RR-Adam uses finite-sum component conditions, random reshuffling,
  and a diminishing epoch learning rate.  Its exponent is 1.
- **M11:** the original `(L0,L1)` paper supplies the backward definition and
  GD/clipping bounds; it has neither source Adam nor the critical exponent.

## Collision verdict

No row is a direct or equivalent collision under the frozen protocol.  This
is a bounded search conclusion, not a novelty claim.  The decisive terminal
comes earlier from source semantics: the frozen `rho=2` parameter quantifier
is undefined, so absence of a collision cannot make the Object eligible.

