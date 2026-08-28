# Conditional-Independence Call Audit

## Corrected lemma field

Lemma 3 must assume that, conditional on one declared sigma-field `F`, the variables `W_1,...,W_n` are conditionally independent and satisfy

\[
\mathbb E(W_i\mid\mathcal F)=0,
\quad |W_i|\le B,
\quad n^{-1}\sum_i\mathbb E(W_i^2\mid\mathcal F)\le\sigma^2.
\]

Only under this field may the conditional moment generating functions be multiplied. The weighted form (B.1a) must likewise say: conditional on `F`, the `xi_i` are conditionally independent, conditionally centered, and bounded, while the weights `c_i` are `F`-measurable.

## Exact falsifier for the old wording

Let `W_1,...,W_200` be iid Rademacher variables and

\[
\mathcal F=\sigma(W_1W_2,W_3W_4,\ldots,W_{199}W_{200}).
\]

The coordinates are unconditionally independent. Each coordinate is conditionally centered given `F`: after a pair product is disclosed, the common free sign in that pair remains symmetric.

On the positive-probability event

\[
A=\{W_1W_2=\cdots=W_{199}W_{200}=1\},
\]

the sample consists of 100 duplicated independent Rademacher signs `R_1,...,R_100`. With `B=sigma=1`, `n=200`, and `z=9`, the old (B.1) threshold is exactly

\[
\sqrt{18/200}+18/600=0.33.
\]

Conditionally on `A`,

\[
P_{200}W=100^{-1}\sum_{k=1}^{100}R_k.
\]

Therefore

\[
\Pr(|P_{200}W|>0.33\mid A)
=\frac{2\sum_{k=0}^{33}{100\choose k}}{2^{100}}
=\frac{553785737846639752356280235}
{633825300114114700748351602688}
\approx 8.73719836912\times10^{-4}.
\]

The claimed bound is `2e^{-9}≈2.46819608173e-4`, smaller by about `6.26900228739e-4`. Thus the old literal lemma is false.

The falsifier violates the corrected assumption. On `A`, `W_1=W_2` almost surely, whereas their conditional marginals are each symmetric. Hence

\[
\Pr(W_1=1,W_2=1\mid A)=1/2\ne1/4
=\Pr(W_1=1\mid A)\Pr(W_2=1\mid A).
\]

## Call-by-call audit

| Call | Conditioning sigma-field | Conditionally independent variables | Centering source | Bound/variance source | Verdict |
|---|---|---|---|---|---|
| Lemma 3 (B.1) abstract proof | declared `F` | `W_i` by corrected premise | corrected premise | corrected premise | closes after wording repair |
| weighted (B.1a) | declared `F`; `c_i` are `F`-measurable | `xi_i` by corrected premise | `E(xi_i|F)=0` | `|xi_i|<=B`; Hoeffding with `sum c_i^2` | closes after wording repair |
| construction of `F_X` event | `F_X=sigma(D2) vee sigma(X_1:n)` | first-half `u_i` | `E(u_i|X_i)=0` | `|u_i|<=B0`, conditional second moments `v` | valid by iid product kernels |
| construction of `F_T` event | `F_T=F_X vee sigma(T_1:n)` | first-half `epsilon_i` | `E(epsilon_i|X_i,T_i)=0` | `|epsilon_i|<=B0` | valid by iid product kernels |
| fixed-comparator square/Bernstein steps for (B.7)/(B.9) | trivial field | iid centered functions of `D2` observations | subtract population mean | fixed comparator plus `B0,B_G` envelopes | unconditional use is a valid special case |
| denominator comparator `D0=P_1(Tu)` | trivial field | iid `Tu-E(Tu)` | `E(Tu)=v` from `T=pi_0+u` and `E(u|X)=0` | fixed `B0` envelope | valid unconditional call |
| concentration of `a0=u/D0` about `w=u/v` | trivial field for the primitive empirical averages | iid bounded functions of first-half observations | population identities for `u`, `u^2`, `Tu` | fixed `B0,v_-` | valid; no random-weight mgf multiplication is used before primitive bounds |
| O term `P_1(epsilon w)` | `F_T` | `epsilon_i` | outcome residual condition | `w_i=u_i/v` is `F_T`-measurable and bounded by `B0/v_-` | valid weighted call |
| O term `P_1{epsilon(hat a-w)}` | `F_T` | `epsilon_i` | outcome residual condition | fitted weights depend only on `D2,X_1:n,T_1:n`; fixed envelopes | valid weighted call |
| O term `P_1{(mu_0-g_mu)w}` | `F_X` | `u_i` | treatment residual condition | `(mu_0-g_mu)/v` is `F_X`-measurable and bounded by `(B0+B_G)/v_-` | valid weighted call |
| R denominator term `P_1(u e_pi)` | `F_X` | `u_i` | treatment residual condition | `e_pi` is fitted on `D2` and evaluated on `X_1:n`; envelope `B0+B_G` | valid weighted call |
| R term `P_1(r_m u)` | `F_X` | `u_i` | treatment residual condition | `r_m` uses `D2` and first-half covariates but no first-half treatments; fixed envelope | valid weighted call |
| R term `P_1{epsilon(u-e_pi)}` | `F_T` | `epsilon_i` | outcome residual condition | coefficient is `F_T`-measurable and bounded | valid weighted call |
| fixed near-best empirical norms | trivial field | iid centered bounded functions | population subtraction | `B0+B_G` | valid unconditional calls |

## Why iid implies the conditional products used above

The observation tuples are iid on a standard-Borel product space. Conditional on the coordinatewise covariates, the regular conditional kernels for the treatment residuals factor across sample index. Conditional on coordinatewise covariates and treatments, the outcome-residual kernels likewise factor. Independence of `D2` permits adjoining `sigma(D2)` without changing those first-half conditional products.

## Unconditional-versus-conditional confusion audit

The only literal confusion is the old abstract lemma and its weighted prose. Actual weighted calls condition on sigma-fields that freeze the weights and preserve coordinatewise conditional independence. Calls using fixed functions are unconditional applications, equivalently conditional applications with the trivial sigma-field. No call conditions on a cross-coordinate statistic analogous to the pair-product falsifier.

## Terminal assessment

`CORRECTABLE LOCAL STATEMENT DEFECT`. The Rademacher-product example proves the old statement false, the corrected premise excludes it, and every actual call satisfies the corrected premise without changing estimator, theorem field, rate, or constants beyond the E2 envelope dependence.
