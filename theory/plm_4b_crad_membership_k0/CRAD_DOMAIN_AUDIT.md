# Exact `c_rad` Domain Audit

Phase: `PLM-4B-CRAD-MEMBERSHIP-K0`

Notation: `c=c_rad`; localized Rademacher complexity is nonnegative; all substantive quotient calculations below use the K0 research question's explicit `r>0`. The separately registered zero-radius syntax defect ZR-001 is not repaired here.

## 1. Literal theorem field

Candidate-C1-R1 defines `rho=(B_0,v_-,v_+,c_rad)` and Theorem 1 states “Fix `B_0>=3`, `0<v_-<=v_+`, and `c_rad`.” It does not state `c_rad>0`, `c_rad>=0`, or any other domain. Thus positivity cannot be supplied by an implicit convention.

## 2. Case `c<0`

Take any declared stochastic budget `s>0`. For every public outcome class and every positive radius,

`R_n(r;Delta G_mu)/(3r) >= 0 > c s`.

Therefore no public pair can satisfy the outcome constraint. The same argument applies when `t>0`. Hence, on ordinary positive-budget cells, `GammaSet_rho(a,s,b,t)` is empty for purely algebraic reasons unrelated to the PLM law. The interior theorem nevertheless assigns a positive two-sided rate for every budget tuple and reserves “empty” only for the variance stratum. The written statement is therefore not meaningful/correct for negative `c`.

At `s=t=0`, the literal quotient also inherits ZR-001. Under a benign positive-radius convention, only zero-complexity difference classes can survive; this does not restore the claimed all-budget theorem.

**Verdict:** negative `c_rad` is impossible as a regularity parameter for the stated all-budget model.

## 3. Case `c=0`: class-collapse lemma

Let `Delta G` be a symmetric difference class containing zero and suppose

`sup_{r>=s,r>0} R_n(r;Delta G)/(3r) <= 0`.

Then `R_n(r;Delta G)=0` at every sufficiently large `r`. If some `h in Delta G` has `||h||_{L2(P_X)}>0`, choose `r>=max{s,||h||_2}`. Symmetry gives

`R_n(r;Delta G) >= E_{X,epsilon}|n^{-1} sum_i epsilon_i h(X_i)| > 0`.

The final strict inequality holds because with positive probability at least one sampled `h(X_i)` is nonzero, and conditional on any nonzero evaluation vector the Rademacher absolute sum has positive expectation. Contradiction. Thus every difference is zero `P_X`-almost surely: the public class is a singleton in `L2(P_X)`.

This conclusion uses positive budgets as well as zero budgets, because the supremum includes arbitrarily large radii. Declaring a larger loose `s` or `t` does not create a nontrivial stochastic class when `c=0`.

## 4. Direct theorem counterexample at `c=0`

Use the positive budget cell

`a=b=0`, `s=t=1`.

There is no `0/0` in this cell. By the class-collapse lemma, every legal public outcome and propensity class is an `L2(P_X)` singleton. Since approximation errors are zero, the first represented public functions equal `mu_0` and `pi_0` almost surely under every compatible law. The nuisances are therefore known.

For `m=2n` observations define

`U_i=T_i-pi_0(X_i)`, `V_i=Y_i-mu_0(X_i)`,

`D_m=m^{-1} sum_i U_i T_i`, `S_m=m^{-1} sum_i U_i V_i`,

and output the target-clipped ratio `S_m/D_m` on `D_m>=v_-/2`, with zero fallback otherwise. This is a public Borel rule. Since

`E D_m=v>=v_-`, `S_m-beta_0 D_m=m^{-1}sum_i u_i epsilon_i`,

and `|u_i|,|epsilon_i|,|u_iT_i|<=B_0^2`, clipping and Chebyshev give

`sup_P E|beta_hat-beta_0| <= [2B_0^2/v_- + 12B_0^4/v_-^2]/sqrt(2n)`.

The bound is uniform over every legal public singleton pair. Hence the outer minimax risk on this cell is `O_rho(n^{-1/2})`.

But the headline terms are

`A=1`, `B=1`, `M=1`, `O=P=0`, so `X=AB+M+O+P=2`.

Theorem 1(I) would require `risk >= c_rho(n^{-1/2}+2)` for some fixed `c_rho>0`, which contradicts the displayed parametric upper bound as `n->infinity`.

**Verdict:** even after granting the most favorable positive-radius convention, the theorem is false at `c_rad=0`. No omitted convention was located that avoids this substantive collapse.

## 5. Case every fixed `c>0`

Define the fixed-tuple scaling

`lambda_rho = min{1, 192 c/23}`.

For every fixed `c>0`, `0<lambda_rho<=1`; it is independent of `n,a,s,b,t`. The P certificate scales its public outcome amplitude by `lambda_rho`; O scales its public propensity amplitude; M scales both public amplitudes. Their normalized complexity coefficients become respectively

- P: `(23/192) lambda_rho <= c`;
- O: `(23/384) lambda_rho <= c/2 <= c`;
- M outcome: `(23/384) lambda_rho <= c/2 <= c`;
- M propensity: `(23/384) lambda_rho <= c/2 <= c`.

The three target gaps lose only fixed factors `lambda_rho`, `lambda_rho`, and `lambda_rho^2`. The independent component certificates prove every remaining native-model obligation.

## Domain verdict

The mathematically coherent headline domain is exactly fixed `c_rad in (0,infinity)` for the audited construction. The current theorem-as-written omitted this necessary restriction. Constants are pointwise in `rho` and necessarily degenerate as `c_rad downarrow 0`, consistently with the class-collapse counterexample.

