# Gate 0 — Exact Object Dictionary for R6-P01

**Gate status:** `PASS WITH MATERIAL CORRECTIONS`  
**Scientific status:** definitions and exact finite-dimensional identities only; no asymptotic theorem is claimed.  
**Program label:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

## 1. Native regression experiment

For width `N` and sample size `n=n_N`, let

- training features `F_N ∈ R^{n×N}` have rows `φ_N(X_i)^T`;
- responses `y_N ∈ R^n` satisfy `Y=f_0(X)+ε`, with `E[ε|X]=0`;
- an ordinary held-out sample be available only through the same feature/label interface;
- the learner observe `(F_N,y_N)`, optimizer specification, regularization, steps, and declared `(n,N,D,T_N)` schedule.

The learner is not given the population covariance, teacher coefficients, source exponent, test density, noise variance, or asymptotic risk exponent. Gate 3 will ask whether these can be estimated from the native experiment.

Use square loss

`L_N(w) = (2n)^{-1} ||F_N w-y_N||_2^2`

and initialize at a declared `w_{0,N}` (zero unless stated otherwise). Ridge can be included only by replacing `H_N` with `H_N+ρ_N I` everywhere and preregistering `ρ_N`; it is not silently optimized from the target exponent.

## 2. SVD and the dimensional repair

Let the thin SVD be

`F_N/√n = U_N Λ_N^{1/2} V_N^T`,

where `U_N∈R^{n×r}`, `V_N∈R^{N×r}`, `Λ_N=diag(λ_1,…,λ_r)`, and `r=rank(F_N)`. Then

- parameter Gram: `H_N=F_N^T F_N/n=V_NΛ_NV_N^T ∈R^{N×N}`;
- response Gram: `K_N=F_NF_N^T/n=U_NΛ_NU_N^T ∈R^{n×n}`;
- right singular vector `v_j∈R^N` cannot be multiplied by `y_N∈R^n`;
- left singular vector `u_j∈R^n` can be multiplied by `y_N`.

The Program Card's expression was ambiguous about whether `u_j` was a right or left eigenvector and omitted the normalization needed to make masses comparable across `n`. It is invalid under the right-eigenvector interpretation.

## 3. Exactly two candidate scalar repairs

Write `r_{0,N}=y_N-F_Nw_{0,N}` and define the effective update eigenvalue

`g_N(λ)=λ p_N(λ)`

for a spectral preconditioner `P_N=p_N(H_N)`.

### Candidate A — response-residual measure (selected)

`μ̂_N^resp = n^{-1} Σ_{j=1}^r |u_j^T r_{0,N}|^2 δ_{g_N(λ_j)}.`

This is dimensionally valid, native-data computable, and normalized so that its total mass is `n^{-1}||Π_range(F_N)r_{0,N}||²`. For zero initialization and stable step size, it gives the exact reducible training-loss transient

`L_N(w_t)-L_N(ŵ_N) = (1/2) ∫ |1-η_N z|^{2t} dμ̂_N^resp(z)`,

where `ŵ_N=H_N^†F_N^Ty_N/n` is the minimum-norm empirical minimizer and the irreducible response-nullspace term cancels.

### Candidate B — initial-gradient energy measure (not selected)

Let `g_{0,N}=F_N^T(F_Nw_{0,N}-y_N)/n`. Then

`μ̂_N^grad = Σ_{j=1}^r |v_j^T g_{0,N}|² δ_{g_N(λ_j)}`

`= n^{-1} Σ_{j=1}^r λ_j |u_j^T r_{0,N}|² δ_{g_N(λ_j)}.`

This is the normalized version closest to the Program Card. It measures gradient energy, not loss energy: recovering the training-loss transient requires division by `λ_j`. Its low-edge index therefore differs by one spectral power and cannot be used interchangeably with Candidate A.

### Unique scalar choice

`μ̂_N^resp` is the unique scalar source statistic retained for R6-P01 because it has a direct exact loss identity and does not insert an extra spectral power by convention. Candidate B is recorded only to close the dimensional ambiguity and is not an alternative downstream target.

## 4. Preconditioner and stability

`P_N=p_N(H_N)` is positive semidefinite and, by functional calculus, always commutes with `H_N`. The update is

`w_{t+1}=w_t-η_NP_N∇L_N(w_t)`.

On `range(H_N)`, its residual filter is

`q_{t,N}(λ)=(1-η_N g_N(λ))^t`.

Stability means `0≤η_N g_N(λ_j)≤2-δ` for every observed nonzero eigenvalue and a fixed declared `δ>0`. Clipping belongs to the optimizer definition and must be fixed without knowing the target exponent.

Natural-gradient/full-whitening terminology is used only when the actual operation is declared. An exact inverse/factorization is not equivalent to applying an inexpensive scalar filter, and its construction cost is not free.

## 5. What “noncommuting” means

Because `[H_N,p_N(H_N)]=0` identically, the Program's noncommuting claim cannot refer to that pair. Let

`Σ_N=E[φ_N(X)φ_N(X)^T]`

be the population test covariance. The finite-sample noncommuting regime is

`[H_N,Σ_N]=H_NΣ_N-Σ_NH_N ≠ 0`,

or, in a source-random formulation, `[H_N,S_N]≠0` for the declared population source covariance `S_N`. The exact scalar severity recorded for a finite instance is

`c_N=||[H_N,Σ_N]||_F/(||H_N||_F||Σ_N||_F)`,

with `c_N>0` witnessing genuine noncommutation. A proof cannot infer asymptotic difficulty from `c_N>0` alone; the relevant eigenvector-overlap limits must also be specified.

“The empirical preconditioner and population source basis do not commute” is henceforth shorthand for `[p_N(H_N),Σ_N]≠0` (or the corresponding source operator), not `[P_N,H_N]≠0`.

## 6. Exact population-risk object

Let

- `R_N(w)=E[(φ_N(X)^Tw-Y)^2 | training sample]`;
- `w_N°∈argmin_w R_N(w)` use the minimum-norm tie rule;
- `A_N=R_N(w_N°)-R_Bayes` be model approximation error;
- `a_N=ŵ_N-w_N°` and `b_N=ŵ_N-w_{0,N}`.

For simplicity take `w_{0,N}=0`; the general declared initialization only changes `b_N`. Then

`w_{t,N}-w_N° = a_N-q_{t,N}(H_N)b_N`.

In the eigenbasis of `H_N`, define the signed bimeasures on effective spectral pairs:

`Γ_N^{ab} = Σ_{j,k} (v_j^Ta_N)(v_k^Tb_N)(v_j^TΣ_Nv_k) δ_{(g_N(λ_j),g_N(λ_k))}`,

`Γ_N^{bb} = Σ_{j,k} (v_j^Tb_N)(v_k^Tb_N)(v_j^TΣ_Nv_k) δ_{(g_N(λ_j),g_N(λ_k))}`.

The exact finite-`N` population excess identity is

`R_N(w_{t,N})-R_N(w_N°)`

`= a_N^TΣ_Na_N - 2 ∬ q_{t,N}(z') dΓ_N^{ab}(z,z') + ∬ q_{t,N}(z)q_{t,N}(z') dΓ_N^{bb}(z,z').`

In a commuting/aligned case, off-diagonal masses vanish and this reduces to one-dimensional positive spectral measures. In the noncommuting case, the scalar `μ̂_N^resp` does not determine these bimeasures and therefore does not, by itself, determine test-risk scaling.

This bimeasure/resolvent object is the exact interpretation of the Program's “label-weighted, sample-dependent, preconditioned resolvent.” It refines rather than replaces the declared central bridge. Its native observability is not assumed and is deferred to Gate 3.

## 7. Low-edge regular variation

A finite atomic measure has no asymptotic edge exponent by itself. For the selected scalar triangular array define

`M_N(x)=μ̂_N^resp([0,x])`.

An edge exponent `α` is meaningful only under an explicit joint limit, for example existence of a deterministic limiting measure `μ` with

`μ([0,x]) ~ c x^α L(1/x)` as `x↓0`,

plus a proved uniform approximation of `M_N` to `μ` on a declared window `x∈[x_N^-,x_N^+]` with both endpoints tending to zero at admissible rates. A regression slope over finitely many atoms is only an estimate. For the noncommuting risk identity, regular variation must be defined for the relevant diagonal/off-diagonal bimeasure functionals, not borrowed from `μ̂_N^resp`.

## 8. Four distinct scaling axes

1. **Fixed-step width asymptotic:** `N,n,D→∞` with `t` fixed. This is a width limit of a finite iterate, not an optimization-time power law.
2. **Joint width–time asymptotic:** `N,n,D,T_N→∞` along one preregistered path, e.g. `T_N=N^χL_T(N)`. Only here may a `T_N^{-a_opt}` term become an `N^{-χa_opt}` term.
3. **Optimization-time asymptotic:** `t→∞` at fixed finite `N`. With a positive smallest effective eigenvalue it is geometric, not a power law; a power requires an infinite/joint low-edge limit.
4. **FLOP/compute asymptotic:** replace steps by an explicitly costed `C_N`. Per-step matrix-vector cost, preconditioner construction, factorization, solves, memory, and tolerances count. This is not implied by an iteration theorem.

The finite-window fitted slope

`â=-Δ log risk/Δ log N`

is a fifth, empirical object and is never identified with any of the four asymptotic exponents without a finite-window error theorem.

## 9. Fair optimizer comparison

The Tournament distinguishes:

- **same iterations:** mathematically clean but not a compute comparison;
- **same matrix-vector oracle calls:** meaningful for iterative polynomial/rational filters when every oracle is declared;
- **same FLOPs/time/memory:** requires preprocessing and solve costs;
- **direct full natural-gradient solve:** a different computational access model unless its factorization/inverse and cost are charged;
- **finite-iteration approximate natural gradient:** admissible only with solver tolerance and condition-number dependence included.

No theorem may use “optimizer changes compute scaling” when it has proved only a same-iteration result.

## 10. Gate 0 verdict

The right-vector/response product and missing normalization are repairable. The unique native scalar statistic is `μ̂_N^resp`; the exact noncommuting population-risk object is a signed bimeasure, and the original two-term risk formula is not an identity. These corrections preserve the original sample-dependent source/resolvent bridge but materially enlarge what that bridge must prove.

**Gate 0:** `PASS WITH MATERIAL CORRECTIONS`. Gate 1 is authorized. The scalar statistic has not been shown sufficient, observable for the population bimeasure, or predictive of test-risk exponents.

