# R6-P04 Frozen Standard-Reduction Audit

## Exact maps

- **R-A:** no convex dual/induced-regularizer map preserves the ordered one-pass trajectory. A static risk minimizer is irrelevant to the terminal SGD iterate.
- **R-B:** fixed-feature kernels and the static Hessian are identical across the two schedules. They cannot determine terminal loss. This blocks a *static spectral explanation*, not a switched-system explanation.
- **R-C:** the data are identical and fully observed. There is no indistinguishability lower bound.
- **R-D:** deterministic sample order is not an iid order statistic or stationary affine Markov chain.
- **R-E:** no memory, query, transcript or communication constraint occurs.
- **R-F:** B1 maps exactly to a switched piecewise-affine system. On `w>0`, `T_A(w)=qw-eta c` and `T_B(w)=w`; on `w<0`, `T_A(w)=w` and `T_B(w)=qw-eta`. Thus any B1 formula obtained solely by composing these maps is standard hybrid-system algebra.

## Frozen adjudication rule

The matched-static witness invalidates fixed-feature/static-surrogate explanations. It does not invalidate R-F. Therefore:

- exact B1 algebra = `ANALYTIC`, but **routine and not a positive signal**;
- a robust B2 graph-composition lemma not automatic from scalar mode composition could pass the reduction audit;
- adding random initialization diversity, neuron labels or an assignment oracle after observing B2 failure is prohibited theorem drift.

