# Corrected joint-fit proof corresponding to (B.9)

## Statement

Fix a legal \(\Gamma\), \(P\in\mathcal P(\Gamma)\), and
\(1\le z\le c_\rho n\). On an event of failure probability at most
\(C_\rho e^{-z}\),
\[
 |\widehat\beta_0-\beta_0|
 +\|\widehat\mu-\mu_0\|_2
 \le C_\rho\{a+s+\bar s+w_z+\rho_n\},
 \qquad w_z=\sqrt{z/n}.                             \tag{B.9*}
\]
The estimator and rate are exactly the frozen ones.

## 1. Deterministic represented comparators

For arbitrary \(\eta>0\), choose a rational
\(\beta^\circ\in[-3,3]\) and represented \(g^\circ\in\mathcal G_\mu\)
such that
\[
 |\beta^\circ-\beta_0|\le\eta,\qquad
 \|g^\circ-\mu_0\|_2\le a+\eta.
\]
Define
\[
 e^\circ=(\beta^\circ-\beta_0)T+(g^\circ-\mu_0),\qquad
 j=(\widehat\beta_0-\beta^\circ)T+(\widehat\mu-g^\circ).
\]
Then \(j\in\mathcal J_\mu\). The comparator is deterministic for fixed
\((\Gamma,P,\eta)\); the learner does not observe it.

Bounded Bernstein concentration for this one fixed comparator gives
\[
 \|e^\circ\|_{2,n}\le C_\rho(a+\eta+w_z)             \tag{K2.1}
\]
on an event with failure at most \(C_\rho e^{-z}\). This event may depend on
the fixed \(P\); the theorem needs a probability bound uniform in its
constants, not one sample event shared by all \(P\).

## 2. Raw basic inequality

Because the fitted pair is a \(\tau_n\)-minimizer and
\[
  Y=\beta_0T+\mu_0+\varepsilon,
\]
comparison with \((\beta^\circ,g^\circ)\) gives exactly
\[
 P_2j^2
 \le 2P_2(\varepsilon j)-2P_2(e^\circ j)+\tau_n.    \tag{K2.2}
\]
No convexity, first-order condition, or population minimizer is used.

Let
\[
 \delta_z=C_\rho(s\vee h_n)+w_z.
\]
The joint-class certificate and the localized-process lemma yield, uniformly
before insertion of the fitted \(j\),
\[
\begin{aligned}
 |P_2(\varepsilon j)|
 &\le C_\rho\{\delta_z\|j\|_2+\delta_z^2\},\\
 |(P_2-P)j^2|
 &\le C_\rho\{\delta_z\|j\|_2+\delta_z^2\}.          \tag{K2.3}
\end{aligned}
\]
The second inequality also implies
\[
 \|j\|_{2,n}\le C_\rho(\|j\|_2+\delta_z).            \tag{K2.4}
\]

## 3. Absorption

Insert (K2.3) into (K2.2), use empirical Cauchy--Schwarz on the comparator
term, and then (K2.4):
\[
\begin{aligned}
 \|j\|_2^2
 &\le C_\rho\{\delta_z\|j\|_2+\delta_z^2\}
    +2\|e^\circ\|_{2,n}\|j\|_{2,n}+\tau_n\\
 &\le C_\rho(\delta_z+\|e^\circ\|_{2,n})\|j\|_2
    +C_\rho\{\delta_z^2+\|e^\circ\|_{2,n}^2+\tau_n\}.
\end{aligned}                                      \tag{K2.5}
\]
Applying \(2xy\le x^2/2+2y^2\) to the only linear occurrence of
\(\|j\|_2\) gives
\[
 \|j\|_2
 \le C_\rho\{\delta_z+a+\eta+w_z+\sqrt{\tau_n}\}.   \tag{K2.6}
\]

Exact curvature (J.3) converts this to
\[
 |\widehat\beta_0-\beta^\circ|
 +\|\widehat\mu-g^\circ\|_2
 \le C_\rho\{\delta_z+a+\eta+w_z+\sqrt{\tau_n}\}.   \tag{K2.7}
\]
Triangle inequalities, \(\sqrt{\tau_n}=n^{-6}=\rho_n\),
\(\delta_z\le C_\rho(\bar s+w_z)\), and \(\eta\downarrow0\) prove
(B.9*). Retaining the original nonnegative \(s\) term reproduces the exact
displayed architecture.

## 4. Quantifier and edge audit

- The joint event is uniform over the countable core before the fitted index is
  inserted.
- The irrational true coefficient is handled only through a deterministic
  rational comparator limit.
- \(s=0\) is legal because \(\delta_z\) retains the \(h_n>0\) floor.
- The approximation comparator is proof-only and is not an input to the learner.
- The argument is pointwise in \(P\) with constants uniform over
  \(\mathcal P(\Gamma)\), which is exactly what the later supremum of expected
  risks requires.
- No stronger assumption is used.

## Verdict on M-002

The original one-sentence transfer was incomplete. Equations (J.1)--(J.5) and
(K2.1)--(K2.7) supply the missing implication. The corrected (B.9*) preserves
the estimator, theorem field, and rate.

