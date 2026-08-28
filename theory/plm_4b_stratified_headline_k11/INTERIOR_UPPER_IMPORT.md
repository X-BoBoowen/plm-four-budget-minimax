# Strict-interior upper import

Verdict: **PASS**.

The imported K3-R1 result controls exactly the Q1 scalar
\(\sup_\Gamma\inf_{\delta_\Gamma}\sup_P\mathbb E_P|\delta_\Gamma-\beta(P)|\)
on the M1 model. Its estimator is defined separately for every fixed public pair \(\Gamma\):

1. M1 supplies known countable pointwise-dense Borel representations of both nuisance classes.
2. The initial fits and candidate branches are measurable functions of the \(2n\) observations and the public inputs.
3. The selector is public: it uses only sample statistics, the known budgets, envelopes, and deterministic constants.
4. A failed or empty branch is sent to the fixed zero fallback.
5. The selected scalar estimate is clipped to the authoritative bounded target interval.

Thus the construction is one Borel estimator before the inner supremum over laws. It does not select after observing the true law and does not exchange the Q1 quantifiers.

K3-R1 states, for all \(n\ge1\) and all budgets in \([0,1]^4\),
\[
R^{\mathrm{pair}}_{n,\rho}(a,s,b,t)
\le C_\star(\rho)\{q+AB+M+O+P\}.
\]
The final tuning node \(\eta\) is a deterministic function of
\((B_0,v_-,v_+,c_{\rm rad})\), as certified by the K3-R1 dependency DAG; it is not an additional margin assumption. The treatment, residual, outcome envelopes, known-budget interface, loss, sample size, and nonempty-pair convention match K5–K10. No assumption beyond \(0<v_-<B_0^2\) is imported. Set \(C_\rho=C_\star(\rho)\).

No polynomial-time claim follows: the countable Borel representation is an information-theoretic measurable interface.

