# Exact O Error Identity

Status: `PROVED ON THE EXACT-NORMALIZATION EVENT`.

The frozen partial-linear model is

\[
Y=\beta_0T+\mu_0(X)+\epsilon,
\qquad E(\epsilon\mid X,T)=0.
\]

Because `P_1(T hat a)=1` exactly,

\[
\begin{aligned}
\widehat\beta_O^{raw}-\beta_0
&=P_1(\epsilon\widehat a)
+P_1\{(\mu_0-\widehat\mu)\widehat a\}\\
&=P_1(\epsilon\widehat a)
+P_1\{(\mu_0-g_\mu)\widehat a\}
+P_1\{(g_\mu-\widehat\mu)\widehat a\}.
\end{aligned}
\tag{1}
\]

Let `w=u/v`.  Adding and subtracting `w` in the first two terms gives the
exact five-term identity

\[
\begin{aligned}
\widehat\beta_O^{raw}-\beta_0
=&\;P_1(\epsilon w)
+P_1\{\epsilon(\widehat a-w)\}\\
&+P_1\{(\mu_0-g_\mu)w\}
+P_1\{(\mu_0-g_\mu)(\widehat a-w)\}\\
&+P_1\{(g_\mu-\widehat\mu)\widehat a\}.
\end{aligned}
\tag{2}
\]

No denominator term is added algebraically to (2): the fitted and oracle
denominator perturbations enter exactly once through the certified bound on
`||hat a-w||_n`.  The same rule applies to approximate-minimizer tolerance.

## Conditioning

Let

\[
\mathcal F_T=\sigma(D_2,X_{1:n},T_{1:n}).
\]

The frozen objective uses D2 and D1 covariates/treatments but no D1 outcome.
Thus `hat a-w` is `F_T`-measurable, while the D1 outcome errors remain
conditionally independent and centered.  Weighted Hoeffding is therefore
legal for the second term of (2).  The third term is centered conditional on
D1 covariates because `E(u|X)=0`.  Fitted substitutions occur only after
uniform class events have been established.

Finally, clipping to `[-3,3]` cannot increase loss because the frozen target
coefficient lies in that interval.

