# Definitions and symbols for first-pass audit

This index is descriptive only. The controlling mathematical definitions are those in the anonymous manuscript.

- Data: two independent halves, each of size `n`, of `Z=(X,T,Y)`; total sample size `N=2n`.
- Model: `T=pi_0(X)+u`, `Y=beta_0 T+mu_0(X)+epsilon`, with `E[u|X]=0`, `E[epsilon|X,T]=0`, and `E[u^2|X]=v` constant in `[v_-,v_+]`.
- Fixed regularity tuple: `rho=(B_0,v_-,v_+,c_rad)`; all stated envelopes are bounded by `B_0`; the target is clipped to `[-3,3]`.
- Public pair: `Gamma=(G_mu,G_pi)` with countable pointwise-dense Borel representations and declared upper budgets `(a,s,b,t) in [0,1]^4`.
- Approximation budgets: `inf_{g in G_mu} ||g-mu_0||_2 <= a` and `inf_{g in G_pi} ||g-pi_0||_2 <= b`.
- Stochastic budgets: localized Rademacher conditions on the public difference classes at every radius at least `s` or `t`.
- Risk order: `R=sup_Gamma inf_{delta_Gamma Borel} sup_{P in P(Gamma)} E_P |delta_Gamma-beta(P)|`.
- Rate coordinates: `q=n^{-1/2}`, `A=a+s^2`, `B=b+t^2`, `M=(s wedge t)^2`, `O=t(a wedge t)`, `P=s(b wedge s)`, and `X=AB+M+O+P`.
- Interior slack: `m_rho=min{1/64,v_-/(4B_0),(B_0-sqrt(v_-))/4}`; it is positive only for `0<v_-<B_0^2`.
- `M1`: the countably represented measurable-access convention. `Q1`: the outer public-pair minimax order above.

Do not replace declared upper budgets by realized learner errors, exchange `sup_Gamma` with `inf_delta`, or infer a pairwise lower bound from a single hard public pair.
