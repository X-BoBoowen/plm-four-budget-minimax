# Gate 2 — K1/K2 Representativeness Audit

**Execution status:** neither K1 nor K2 was executed. No deterministic-equivalent system was solved, no symbolic enumeration was run, and no numerical observation was used.  
**Gate verdict:** `FATAL — K2 CANNOT REPRESENT THE CLAIMED HARD-EDGE PROGRAM`.  
**Frozen terminal mapping:** `KILL R6-P01 — KERNEL NOT REPRESENTATIVE`.

## 1. K1 exact family — commuting consistency check only

### 1.1 Family

Let `H` be a compact positive operator with common eigenbasis `(e_i)_{i≥1}` and

`λ_i = c_λ i^{-r}(1+o(1)),  r=1+s>1`.

Let the initialization/teacher error coefficients satisfy

`θ_i² = c_θ i^{-b}(1+o(1)),  b>0`,

so the objective-loss weights are

`m_i=λ_iθ_i² ~ c_λc_θ i^{-(r+b)}`.

For `q∈[0,1)`, define a preregistered power preconditioner

`p_q(λ)=c_p λ^{-q}`

and effective eigenvalue `g_q(λ)=c_pλ^{1-q}`. Choose a fixed stable step satisfying `η c_p λ_1^{1-q}<2`. For width truncation `N` and schedule `T_N=N^χL_T(N)`, `χ>0`, define

`E_{N,T_N}(q)=Σ_{i≤N} m_i(1-ηg_q(λ_i))^{2T_N}+Σ_{i>N}m_i`.

This is a diagonal infinite-quadratic microcosm, not a random-feature generalization model.

### 1.2 Legitimate parameter range

- `s>0`, `b>0`, `q∈[0,1)`, `χ>0`;
- positive leading constants bounded on a compact set;
- any slowly varying terms must be preregistered and satisfy second-order conditions sufficient for a two-sided Tauberian remainder;
- `q=1` is excluded from the power-law diagram because it produces constant effective eigenvalues/direct inversion and an exponential transient while changing computational access.

### 1.3 Standard phase diagram

For the pure powers, ordinary integral/Karamata transfer gives

`Σ_{i>N}m_i ~ (c_λc_θ/(s+b))N^{-(s+b)}`

and, before finite-width saturation,

`Σ_{i≥1}m_i exp(-2ηc_pT λ_i^{1-q})`

`~ C(s,b,q,η,c_λ,c_p,c_θ) T^{-a_time(q)}`,

where

`a_time(q)=(s+b)/((1+s)(1-q))`.

Along `T_N≈N^χ`, the commuting active exponent is

`a_K1(q)=min{s+b, χ a_time(q)}`,

subject to the separately proved finite-`N` remainder. The three preregistered cases are:

1. **Exponent-change algebraic pair:** `q=0` versus a fixed `q=q_1∈(0,1)` in a regime where `χa_time(0)<s+b` and one active minimum changes.
2. **Prefactor-only algebraic pair:** `p_1(λ)=c_1λ^{-q}` versus `p_2(λ)=c_2λ^{-q}`, same `q`, with matched stability and the same active exponent.
3. **Crossover pair:** different fixed `q` values while `s+b` dominates both asymptotically; optimization terms can change the finite transition scale but not the ultimate width exponent.

### 1.4 What is already standard

- diagonal filter representation;
- regular-variation sum/integral asymptotics;
- the pushforward `λ→λp_q(λ)`;
- active-min bookkeeping after fixing `T_N`;
- fixed-finite-`N` eventual geometric convergence.

Accordingly, even a completely correct K1 supplies no positive paper signal. It only checks dimensions, exponent conventions and phase labels. It is already covered in substance by fixed-quadratic spectral-dimension, z-transform, and power-law optimization theory.

## 2. K2 as stated by the generated Program

### 2.1 Exact finite family

The strongest literal reading of “fixed two-block covariance, fixed aspect ratios and a finite system of Stieltjes-transform equations” is:

- dimensions `N_1=⌊ρN⌋`, `N_2=N-N_1`, fixed `ρ∈(0,1)`;
- population covariance

  `Σ_N=diag(aI_{N_1},bI_{N_2})`, with fixed `0<a<b<∞`;

- Gaussian design `F_N=Z_NΣ_N^{1/2}`, `Z_{ij}~N(0,1)` with the row normalization absorbed so `H_N=F_N^TF_N/n` has an `O(1)` spectrum;
- proportional path `N/n→γ∈(0,∞)` and, if random features are retained, a separately fixed `D/N→δ∈(0,∞)`;
- teacher `β_N=(β_{1,N},β_{2,N})` with fixed limiting block energies `||β_{ell,N}||²/N_ell→τ_ell²` and no use of the empirical eigenbasis;
- labels `y_N=F_Nβ_N+ε_N`, with independent centered noise of declared variance;
- empirical filter `P_{q,N}=p_q(H_N)`, `p_q(λ)=min{λ^{-q},c_clip}` with every constant fixed independently of unknown tail/source parameters;
- population risk operator `Σ_N` and square prediction risk;
- same data, teacher, aspect ratios, initialization and `T_N=N^χL_T(N)` schedule for both optimizers.

### 2.2 Genuine noncommutation

Partition `H_N` into the population blocks. Since `a≠b`,

`[H_N,Σ_N] = [[0,(b-a)H_{12}],[(a-b)H_{21},0]]`.

For Gaussian design with both block sizes positive, `H_{12}≠0` almost surely, so

`||[H_N,Σ_N]||_F²=2(a-b)²||H_{12}||_F²>0`

almost surely. Thus K2 can witness noncommutation. This fact alone does not make K2 representative.

## 3. Fatal low-edge representativeness failure

The two-block population measure is

`ρδ_a+(1-ρ)δ_b`.

It has only two bounded population scales and no population low-edge regular-variation family. Its proportional sample spectrum has only the following relevant possibilities:

1. a positive lower edge away from the interpolation threshold;
2. an exact zero atom in an overparameterized regime;
3. a critical Marchenko–Pastur-type hard edge at a specially tuned aspect ratio.

The critical hard-edge exponent, when present, is fixed by the sample-covariance universality class and aspect-ratio criticality. It does not encode the continuously varying covariance/source tails `(s,b)` that define K1 and the paper target. Fixed block energies `(τ_1,τ_2)` likewise cannot represent a source tail `θ_i²~i^{-b}` across vanishing eigenvalues.

Therefore K2 cannot answer whether the R6 controlling index survives noncommutation for the advertised regular-variation class. At most it tests a bounded-spectrum or critical-MP special case.

## 4. Preregistered K2 pairs and why they are invalid signals

### Pair E — nominal exponent-change pair

- same critical two-block instance and schedule;
- optimizer 1: `p_0(λ)=1`;
- optimizer 2: `p_q(λ)=λ^{-q}`, fixed `q∈(0,1)`, with fixed clipping.

Any edge-exponent change in this family follows mechanically from the declared map `g_q(λ)=λ^{1-q}`. The optimizer definition has written the new tail exponent into the abscissa. K2 would not test whether sample-dependent source overlaps or the noncommuting risk bimeasure changes the exponent. This is exactly the frozen pseudo-mechanism exclusion.

### Pair P — nominal prefactor-only pair

- same two-block instance and schedule;
- `p_1(λ)=c_1` and `p_2(λ)=c_2`, with stable fixed constants and no other change.

This pair has the same effective edge exponent and only rescales time. It is a valid scalar control but is already a commuting/Tauberian prefactor calculation. It does not validate the noncommuting bridge.

No third pair may be added to rescue the Tournament. Changing block spectra, source energies, proportions, clipping, or schedule across optimizers would violate the same-instance rule.

## 5. Attempted representative repair and why it is not a bounded K2

To carry the claimed mechanism, K2 would need each growing block to have an internal spectral array approaching zero, for example

`Σ_N=R_N diag(Λ_{1,N},Λ_{2,N})R_N^T`

with blockwise empirical measures and source weights having preregistered regular-variation indices, while empirical `H_N` and the population/source operator remain noncommuting. It would also need uniform control as the evaluation parameter approaches the hard edge and as the filter degree/time grows.

That repair destroys the reasons K2 was bounded:

- the covariance is no longer a two-atom model represented by finitely many block scalars;
- the fixed-point object becomes measure/operator-valued at a degenerating edge;
- source-weighted bilinear control and a growing filter require the very uniform theorem that constitutes the proposed full central bridge;
- a finite two-equation calculation no longer decides the general family.

Thus the repair is not a refinement of K2. It asks K2 to contain the main theorem. Success in the original two-block family would still require an independent universality/representation lift to the power-tail class; that is a second breakthrough relative to the bounded kernel.

## 6. Native-access and fairness checks

The literal K2 can use only `F_N,y_N` and the declared empirical filter. It may not choose `q`, clipping, step size, block rotation, or stopping schedule from `(s,b)` or the desired answer. Full inversion must be charged as a solve, not one iteration. These rules are coherent but do not repair representativeness.

Both nominal pairs can be placed on the same data and schedule. That satisfies fairness, yet the only exponent pair is filter-injected and the only honest prefactor pair is a standard time rescaling. Neither is a decision-changing test of the claimed bridge.

## 7. Two-sided decision test

- **Negative direction:** a two-block counterexample could disprove an overbroad scalar-sufficiency claim, so K2 has some negative value.
- **Positive direction:** a successful two-block deterministic equivalent cannot support the regular-varying source/covariance theorem because the family lacks its defining tail degrees of freedom.

A kernel whose negative result can kill but whose positive result cannot justify continued investment is not the frozen two-sided allocation test. K2 therefore fails `G6 decision-changing kernel` and the explicit Phase 3R6 representativeness condition.

## 8. Gate 2 terminal verdict

K1 is a standard commuting consistency calculation. Literal K2 is genuinely noncommuting but cannot simultaneously represent:

1. the regular-varying low edge;
2. source-tail alignment;
3. a non-injected exponent/prefactor boundary;
4. a bounded finite fixed-point kernel whose positive result lifts without another theorem.

The failure is structural, not an unsuccessful search or lack of proof effort.

**First fatal gate:** Gate 2.  
**Primary fatal reason:** `KERNEL NOT REPRESENTATIVE`.  
**Required terminal state:** `KILL R6-P01 — KERNEL NOT REPRESENTATIVE`.

Under the frozen protocol, Gates 3–5 receive no substantive rescue audit.

