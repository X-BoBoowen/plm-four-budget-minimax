# Strict-interior lower assembly

Fix one strict-interior tuple \(\rho\). The accepted native results state, for the same authoritative risk, all \(n\ge1\), and all budgets,
\[
R\ge c_{q,\rho}q,\quad R\ge c_{P,\rho}P,\quad
R\ge c_{O,\rho}O,\quad R\ge c_{ab,\rho}ab,\quad
R\ge c_{M,\rho}M.
\]
Each coefficient is strictly positive and depends only on \(\rho\). The hard public pairs may differ: this is valid because each is a witness for the same outer supremum over public pairs. No prior, Bayes risk, or likelihood experiment is added across kernels.

Let
\[
c_{\min,\rho}=\min\{c_{q,\rho},c_{P,\rho},c_{O,\rho},c_{ab,\rho},c_{M,\rho}\}>0.
\]
Then, line by line,
\[
R\ge c_{\min,\rho}\max\{q,ab,M,O,P\},
\]
\[
\max\{q,ab,M,O,P\}\ge \frac15(q+ab+M+O+P),
\]
and K8 gives, with \(S_0=ab+M+O+P\),
\[
S_0\le X\le2S_0.
\]
The needed direction is \(X\le2S_0\), equivalently \(S_0\ge X/2\). Hence
\[
R\ge\frac{c_{\min,\rho}}5(q+S_0)
\ge\frac{c_{\min,\rho}}5\left(q+\frac X2\right)
\ge\frac{c_{\min,\rho}}{10}(q+X).
\]
The last inequality uses \(q+X/2\ge(q+X)/2\). The factors are therefore five terms, the K8 factor two, and total ten.

All five imported bounds use expected absolute error and \(N=2n\). They cover boundary budget values, including zeros, through their accepted all-budget statements. The historical source expression \(q+AB+M\) is not a proof input.

An explicit compatible choice from the accepted kernels is
\[
d_\rho=\min\{B_0/16,B_0/(16\sqrt{v_-})\},
\]
\[
m_\rho=\min\{1/64,v_-/(4B_0),(B_0-\sqrt{v_-})/4\},
\]
\[
c_{q,\rho}=3d_\rho/8,
\quad c_{P,\rho}=\min\{m_\rho/(4096v_-),3d_\rho/32\},
\]
\[
c_{O,\rho}=\min\{m_\rho/[8192(v_-+m_\rho^2/16)],3d_\rho/32\},
\]
\[
c_{ab,\rho}=\min\{3m_\rho/(8192v_-),3d_\rho/32\},
\]
\[
c_{M,\rho}=\min\{m_\rho/[8192(v_-+m_\rho^2/16)],c_{q,\rho}/4\}.
\]
They are strictly positive exactly when \(0<v_-<B_0^2\).

