# SYMCURR-K0 frozen model

**Frozen:** `2026-08-12T14:08:31.9758104+08:00`.

The network and empirical loss are

\[
f_\theta(x)=\sum_{j=1}^{m}a_j[ w_j^\top x+b_j]_+,
\qquad L_D(\theta)=\frac1{2n}\sum_{i=1}^n(f_\theta(x_i)-y_i)^2.
\]

- `d in {1,2}`, `m in {2,3}`, `n in {2,3,4}`;
- all data, labels, initialization centers, and step size are rational;
- `a_j,w_j,b_j` all train by the exact single-example squared-loss gradient;
- fixed rational `eta`; no schedule or regularizer;
- `ReLU'(0)=0`;
- curriculum `C` is a permutation of all `n` indices, repeated indefinitely;
- paired comparisons use identical data, model, `eta`, and initial parameter;
- differentiable periodic-orbit claims require a strict nonzero preactivation margin at every visit;
- neuron labels and general-position/favorable-sign conditioning are unavailable.

An exchangeable natural initialization law, if used, is fixed as independent uniform coordinates on a declared rational box common to both curricula. Its density may not be concentrated after observing a witness; probability bounds must be volume ratios in that predeclared box.

Fixed gates, leaky ReLU, random features, NTK/lazy dynamics, finite one-shot curricula, adaptive optimizers, and large-scale experiments are outside the model.

