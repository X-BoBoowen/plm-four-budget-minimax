# Budget and localized-complexity certificate

## M1 and candidate envelope

`Gamma*` is finite, so listing its elements is a sequential-M1 representation with measurable evaluations. The zero function is included in both classes.

For the outcome class, Candidate-C5 gives

`kappa_P<=2gamma_P<=lambda_rho s/128<=lambda_rho/128<=B_G`,

and `eta_M<=lambda_rho/256<=B_G`.

For the propensity class,

`gamma_O<=lambda_rho/256<=B_G`, `gamma_M<=lambda_rho/256<=B_G`.

Because the classes are unions rather than sums, the pointwise envelope is the maximum of these amplitudes. The common candidate envelope holds.

## Approximation infima

Orthogonality makes enlargement harmless, not merely upper-bounded:

- q has both truths zero, hence both infima are zero;
- P outcome truths are explicitly in `G_mu*`; its propensity truths use `J_P`, while `G_pi*` uses only `J_O∪J_M` plus zero, so zero is the exact best approximation and the distance is `eta_P<=b`;
- O propensity truth is in `G_pi*`; its nonzero outcome truth uses `J_O`, orthogonal to `J_P∪J_M`, so its exact distance to `G_mu*` is `eta_O<=a`;
- ab truths use `J_ab`, disjoint from every public frequency, so zero remains the exact best candidate; Candidate-C5's `eta_ab<=b` and `kappa_ab<=a` certify the budgets;
- M truths are explicitly in the two public classes, hence approximation error zero.

For an off-class truth `c phi_j` and any nonzero public candidate `d phi_k` with `j!=k`,

`||c phi_j-d phi_k||_2^2=c^2+d^2>c^2=||c phi_j||_2^2`.

Therefore the enlarged class cannot erase a required approximation cell.

## Outcome stochastic budget

Let `p_s=ceil(exp(64Ns^2))` whenever the outcome class is nontrivial. Active M implies `p_M<=p_s`; active P has `p_P=p_s`. Hence

`|G_mu*|=1+4p_P+2p_M<=7p_s`,

`|Delta G_mu*|<=49p_s^2<=196 exp(128Ns^2)`.

Every nontrivial outcome dictionary implies `Ns^2>=8`. Since `e>2`, `196<256<e^8`, so

`log |Delta G_mu*|<129Ns^2=258ns^2`.

The difference-class empirical envelope is at most twice

`H_mu=max{kappa_P,eta_M}<=lambda_rho s/128`.

Massart's finite-class bound, valid globally and therefore for every localized subset, gives

`R_n(r;Delta G_mu*) < 46 H_mu s <= (23lambda_rho/64)s^2`.

For every `r>=s`, `r>0`,

`R_n(r)/(3r) <= (23lambda_rho/192)s <= c_rad s`.

## Propensity stochastic budget

Let `p_t=ceil(exp(64Nt^2))` whenever the propensity class is nontrivial. Then

`|G_pi*|=1+2p_O+2p_M<=5p_t`,

`|Delta G_pi*|<=25p_t^2<=100 exp(128Nt^2)`.

Nontriviality implies `Nt^2>=8`; because `100<e^8`,

`log |Delta G_pi*|<129Nt^2=258nt^2`.

The largest propensity amplitude obeys

`H_pi=max{gamma_O,gamma_M}<=lambda_rho t/256`.

Thus

`R_n(r;Delta G_pi*)<46H_pi t<=23lambda_rho t^2/128`,

and, for every `r>=t`, `r>0`,

`R_n(r)/(3r)<=23lambda_rho t/384<=c_rad t/2<=c_rad t`.

## Zero budgets

If `s=0`, neither P nor M can be active and `G_mu*={0}`. If `t=0`, neither O nor M can be active and `G_pi*={0}`. Hence the respective difference class is exactly zero at every positive radius. No quotient at radius zero is used.

## Why the ab band is not public

Putting ab characters into either public class is unnecessary and can violate a small or zero stochastic budget because its dictionary size depends on `a^2+b^2`, not `s^2` or `t^2`. The frozen route places ab only in off-class truths. The hostile complexity-inflation mutation verifies that the forbidden inclusion is detected.
