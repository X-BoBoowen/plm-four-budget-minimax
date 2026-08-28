# F3 probe protocol

Status: frozen before execution. Runtime ceiling: 180 seconds, CPU only.

1. Prove the identical-neuron diagonal is invariant for every curriculum.
2. Derive the exact one-sample Jacobian restricted to the zero-sum transverse
   neuron mode along the diagonal.
3. Compare products for two sample orders and one/two epochs.
4. Test whether width three produces anything beyond two repeated transverse
   blocks.
5. Separate exact symmetry (probability zero for continuous densities), a
   certified near-diagonal tube, and sampled heuristics.
6. Require different terminal dataset functions, not parameter permutations.

Tests precede code: diagonal invariance; permutation equivariance; exact
transverse Jacobian against rational directional differences where the gate is
fixed; Fraction/float agreement; equality-gate reporting; and residual output.
Coverage cases are `(1,2,2,1)`, `(1,3,3,2)`, `(2,3,4,2)`, with zero/nonzero
bias, separable/nonseparable labels, identical/near/nonidentical neurons,
permutations and LR spectral/equality boundaries.

