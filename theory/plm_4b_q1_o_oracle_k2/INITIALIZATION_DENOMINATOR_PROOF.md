# Initialization Denominator Proof

Status: `PROVED WITH ACTIVE AND INACTIVE FLOOR`.

Let `e_pi=hat pi-pi_0`, and keep the oracle and fitted denominators distinct:

\[
D_O=P_1(Tu),\qquad
\widehat D_O=P_1\{T(T-\widehat\pi(X))\}
=D_O-P_1(Te_\pi),
\]

\[
\widetilde D_O=(v_-/2)\vee\widehat D_O.
\tag{1}
\]

On the oracle-denominator event, `D_O>=v_-/2`.  Since projection onto
`[v_-/2,infinity)` is one-Lipschitz and leaves `D_O` fixed,

\[
|\widetilde D_O-D_O|
\le|\widehat D_O-D_O|=|P_1(Te_\pi)|
\le B_0\|e_\pi\|_n.
\tag{2}
\]

This single inequality covers both cases:

- if the floor is inactive, it is the direct fitted-denominator expansion;
- if the floor is active, the same nonexpansive projection bound applies.

There is no claim that the floor must be inactive.

Since both denominators in (1)-(2) are at least `v_-/2`, boundedness of `u`
and the empirical propensity certificate imply

\[
\begin{aligned}
\|\widetilde a-a_0\|_n
&=\left\|{u-e_\pi\over\widetilde D_O}-{u\over D_O}\right\|_n\\
&\le {2\over v_-}\|e_\pi\|_n
+{4\over v_-^2}\|u\|_n|\widetilde D_O-D_O|\\
&\le C\|e_\pi\|_n
\le C(d_\pi+w_z).
\end{aligned}
\tag{3}
\]

Equation (3) separately accounts for propensity approximation, stochastic
fit error, the fitted-denominator perturbation, and the floor.  The
`rho_n` comparator/optimization slack is contained in the deterministic
definition of `d_pi`; the arbitrary-confidence deviation remains `w_z`.

On the registered good event, `D_O>=v_-/2` also implies that `T_{1:n}` is
nonzero, so the normalization hyperplane exists and no erroneous zero
fallback is triggered.  Outside that event the final clipped loss is bounded
and its probability is charged in the all-`z` theorem.

