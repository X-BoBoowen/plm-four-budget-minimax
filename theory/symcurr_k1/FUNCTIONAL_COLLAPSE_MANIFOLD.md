# Functional-collapse manifold

## Definition and normalization

Let `p=d+2` and write one neuron as `q=(a,h)`, with
`h=(w,b)`.  Define

\[
\mathcal C_+=\{(q_1,\ldots,q_m):q_j=c_jq,\ c_j>0\}.
\]

The representation `(c,q)` has the gauge
`(c,q) -> (c/s,sq)` for `s>0`.  We fix it by
`sum_j c_j^2=m`; positivity removes the residual sign ambiguity.

## G1 — exact one-step invariance

For sample `(u,y)`, where `u=(x,1)`, assume a common strict gate.  Positive
homogeneity gives `[c_j h^T u]_+=c_j[h^T u]_+`, so the network residual is

\[
r=\Big(\sum_j c_j^2\Big)a[h^\top u]_+-y.
\]

If the common gate is active, exact single-sample SGD gives

\[
\begin{aligned}
a_j^+&=c_ja-\eta r c_j[h^\top u]_+
      =c_j\{a-\eta r[h^\top u]_+\},\\
h_j^+&=c_jh-\eta r c_ja u
      =c_j\{h-\eta r a u\}.
\end{aligned}
\]

If the common gate is inactive, every gradient is zero and the same identity
holds with `q^+=q`.  Thus `q_j^+=c_jq^+` and every `c_j` is preserved exactly.
Strictness is used only to obtain a differentiable common branch; the algebraic
invariance also holds for the frozen convention `ReLU'(0)=0` when all
preactivations vanish together.

**Verdict:** G1 is `EXACT PROOF`.

## G2 — function-space meaning

For dataset points `u_i`, neuron `j` contributes

\[
v_j=(a_j[h_j^\top u_i]_+)_{i=1}^n
    =c_j^2(a[h^\top u_i]_+)_{i=1}^n=c_j^2v(q).
\]

All nonzero contribution vectors are therefore positive-proportional.  Unequal
`c_j` values change the decomposition weights but not the feature direction;
they do not constitute specialization.  Permuting neurons permutes the
vectors, and positive-homogeneous gauge changes leave the represented
parameters and proportionality relation invariant.

**Verdict:** G2 is `EXACT PROOF`.  `C_+` is a functional-collapse manifold,
not merely the equal-parameter locus.

## Periodic-family lift

Under `sum_j c_j^2=m`, the base update is exactly the width-`m` symmetric
update.  Hence every base period-`L` point `q_*` lifts to the exact family

\[
\{(c_1q_*,\ldots,c_mq_*):c_j>0,\ \sum_jc_j^2=m\},
\]

and the ratio coordinates are constants of motion.  This statement supplies
existence and invariance only; it does not supply a full-space attracting tube.

