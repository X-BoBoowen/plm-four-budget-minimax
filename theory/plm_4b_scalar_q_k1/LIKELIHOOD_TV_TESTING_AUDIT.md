# Likelihood, TV, and Testing Audit

## Common reference and exact one-sample calculation

Let \(Q\) be uniform on the four atoms \((t,r)\in\{\pm\sqrt{v_0}\}\times\{\pm1\}\). Directly from the conditional law,

\[
P_{\theta}(t,r)
=\frac14\left(1+\frac{2r\theta t}{B_0}\right).
\]

For \(\delta_n=d_\rho^\star/\sqrt n\), define

\[
h(t,r)=\frac{2r\delta_nt}{B_0}.
\]

Then

\[
\frac{dP_{+\delta_n}}{dQ}=1+h,
\qquad
\frac{dP_{-\delta_n}}{dQ}=1-h,
\qquad
\mathbb E_Qh=0.
\]

Because \(r^2=1\) and \(t^2=v_0\),

\[
K_q:=\mathbb E_Qh^2
=\frac{4(d_\rho^\star)^2v_0}{nB_0^2}
\le\frac1{64n}.
\]

The cap also gives \(|h|\le1/(8\sqrt n)\le1/8\), so both likelihood ratios are strictly positive. The diagonal and cross Gram entries are \(1+K_q\) and \(1-K_q\).

## Certified \(2n\)-sample distance

For each label and \(N=2n\), product independence gives the exact identity

\[
\chi^2(P_{\pm\delta_n}^{N},Q^N)
=(1+K_q)^N-1.
\]

Since \(NK_q\le1/32\),

\[
(1+K_q)^N\le e^{NK_q}\le e^{1/32}.
\]

This audit avoids a floating-point evaluation of \(e^{1/32}\). For \(0<x<1\),

\[
e^x=\sum_{k\ge0}\frac{x^k}{k!}
<\sum_{k\ge0}x^k=\frac1{1-x}.
\]

At \(x=1/32\), this yields

\[
\chi^2(P_{\pm\delta_n}^{2n},Q^{2n})
<\frac{32}{31}-1=\frac1{31}<\frac1{16}.
\]

Consequently

\[
\operatorname{TV}(P_{\pm\delta_n}^{2n},Q^{2n})
\le\frac12\sqrt{\chi^2}
<\frac1{2\sqrt{31}}<\frac3{32},
\]

where the last comparison is exact because \(1/124<9/1024\). The triangle inequality gives

\[
\operatorname{TV}(P_{+\delta_n}^{2n},P_{-\delta_n}^{2n})
<\frac3{16}<\frac14.
\]

This is strictly stronger than the testing threshold used by the existing scalar argument.

## Expected absolute-loss conversion

The target separation is

\[
\Delta=\frac{2d_\rho^\star}{\sqrt n}.
\]

For any Borel decision rule, the two-point expected-loss inequality gives

\[
\max_{\omega\in\{-1,+1\}}
\mathbb E_\omega|\widehat\beta-\beta_\omega|
\ge\frac\Delta4\{1-\operatorname{TV}(P_+^{2n},P_-^{2n})\}
>\frac{3d_\rho^\star}{8\sqrt n}.
\]

The non-strict conservative certificate is therefore \(c_{q,\rho}^\star=3d_\rho^\star/8\). It is positive and fixed before \(n\), the public pair, the label, and the learner.

## Worst point

The largest certified one-sample perturbation occurs when the variance-adjusted cap is active and \(K_q=1/(64n)\). For fixed \(n\), the exact product quantity is then \((1+1/(64n))^{2n}-1\). Its large-\(n\) limit is \(e^{1/32}-1\), still strictly below \(1/31\); no finite or limiting point reaches the \(1/16\) chi-square or \(1/4\) cross-TV thresholds.

Verdict: likelihood positivity, exact product second moment, TV conversion, and Le Cam expected-\(L_1\) constant all pass.
