# SYMCURR-K0 primary-source ledger

## Newly successful full texts (6/14)

### K0-N01 — Arjevani and Field, *On the Principle of Least Symmetry Breaking in Shallow ReLU Models*

- Full text: https://arxiv.org/pdf/1912.11939
- Model/dynamics: population squared loss for shallow ReLU student--teacher
  models; symmetry of critical points, with experiments using SGD.
- Theorem object: isotropy subgroups, invariant fixed subspaces, continuous
  scaling conservation for gradient flow.
- Order protocol: no deterministic same-multiset periodic comparison.
- Relation: directly supplies permutation/scaling ancestry and warns that
  tangent fixed-space spectra say nothing about transverse directions.  It does
  not give the samplewise periodic transport identity or an open specialization
  basin selected by order.

### K0-N02 — Kim and Lee, *Gradient Descent with Large Step Size Restores Symmetry in Deep Linear Networks with Multi-Pathway*

- Full text: https://arxiv.org/pdf/2606.05219
- Model/dynamics: deep linear multipath networks, full-batch discrete GD, large
  step size/edge-of-stability normal forms.
- Theorem object: sharpness reduction by balanced pathways and local two-step
  contraction/rebalancing; global entry is explicitly not proved.
- Order protocol: no sample permutations or ReLU gates.
- Relation: closest current discrete-time symmetry-restoration mechanism.  It
  reinforces the need for a nonlinear basin proof but does not collide with K0.

### K0-N03 — Bianchi, Hachem and Schechtman, *Convergence of Constant Step Stochastic Gradient Descent for Non-smooth Non-convex Functions*

- Full text: https://arxiv.org/pdf/2005.08513
- Model/dynamics: random constant-step SGD for nonsmooth nonconvex objectives;
  Markov kernels and small-step differential-inclusion limits.
- Conclusion: almost-everywhere gradient validity, invariant-distribution and
  small-step asymptotics under assumptions.
- Order protocol: stochastic sampling, not a deterministic periodic word.
- Relation: does not provide sample-order specialization or periodic Floquet
  decomposition; prevents treating generic nonsmooth SGD asymptotics as K0's
  missing basin theorem.

### K0-N04 — Kühn and Rosenow, *Explaining Near-Zero Hessian Eigenvalues Through Approximate Symmetries in Neural Networks*

- Full text: https://arxiv.org/pdf/2607.07845
- Model/dynamics: linear and ReLU network Hessians; exact and weakly broken
  continuous symmetries, including two-layer student--teacher examples.
- Conclusion: symmetry generators yield Hessian zero modes at critical points;
  ReLU retains exact diagonal rescaling modes and approximate other modes.
- Order protocol: no samplewise periodic SGD.
- Relation: close 2026 ancestry for neutral/near-neutral directions, but its
  object is static Hessian/Fisher geometry rather than K0 epoch transport.

### K0-N05 — Arjevani and Field, *Analytic Characterization of the Hessian in Shallow ReLU Models: A Tale of Symmetry*

- Full text: https://arxiv.org/pdf/2008.01805
- Model/dynamics: Gaussian population two-layer ReLU squared-loss landscape.
- Conclusion: representation-theoretic analytic Hessian spectra at symmetric
  critical families.
- Order protocol: no finite dataset permutation or periodic SGD.
- Relation: direct ancestor of the tangent/standard representation split; no
  periodic orbit, phase rotation, or functional basin result.

### K0-N06 — Du, Hu and Lee, *Algorithmic Regularization in Learning Deep Homogeneous Models: Layers are Automatically Balanced*

- Full text: https://proceedings.neurips.cc/paper_files/paper/2018/file/fe131d7f5a6b38b23cc967316c13dae2-Paper.pdf
- Model/dynamics: homogeneous deep models; gradient-flow invariants plus
  discrete-GD matrix-factorization results.
- Conclusion: differences of layer squared norms are conserved in gradient
  flow; related balancing/convergence for specified discrete factor models.
- Order protocol: no cyclic per-example ReLU SGD.
- Relation: closest homogeneity/conservation ancestor.  It does not state
  `M_iq_t=q_{t+1}` for the neuron-splitting transverse block.

## Mandatory primary rechecks from D0

### K0-R01/R02 — Tian 2017 and Tian 2020

Population teacher--student ReLU gradient dynamics and specialization/observer
mechanisms.  They use population/full-gradient or stochastic convergence
settings without deterministic same-multiset periodic-order attractor control.

### K0-R03 — Arjevani and Field 2022, *Annihilation of Spurious Minima*

Static population loss/Hessian result: adding neurons can turn symmetric
spurious minima into standard-representation saddles.  No periodic sample maps,
common initialization basin, or order-selected specialization.

### K0-R04 — Jarvis et al. 2025, *Make Haste Slowly*

Fixed/copied-gate representation dynamics.  Its gate access is supplied by the
comparison path and therefore cannot provide K0's endogenous native exclusion;
it strengthens the matched fixed-gate reduction gate.

### K0-R05 — Kunin et al. 2025, *Alternating Gradient Flows*

Alternating fast/slow population feature-learning flows and dormant-feature
activation.  Alternation is across parameter blocks, not sample permutations;
no finite-width periodic symmetric orbit theorem.

### K0-R06 — Koloskova et al. 2024

Incremental gradients for nonconvex smooth finite sums, including arbitrary
orders and convergence/error complexity.  No ReLU gate, neuron symmetry, or
functional specialization object.

### K0-R07 — Safran and Shamir 2020

Random-shuffling SGD rate theory.  Its conclusion is optimization error under
random permutations, not deterministic periodic attractor selection.

