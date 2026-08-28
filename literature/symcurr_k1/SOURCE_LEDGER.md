# SYMCURR-K1 primary-source ledger

## Newly read primary full texts

### K1-N01 — Zhang, Zhang and Luo (2025), homogeneous-network embedding

- **Full text:** https://arxiv.org/pdf/2505.12419
- **Exact theorem fields:** Definition 4.6 splits one hidden neuron with
  nonnegative coefficients satisfying `sum c_i^2=1` and scales both incoming
  and outgoing weights by `c_i`.  Theorem 4.8 proves linear isometry, output
  preservation, and subgradient preservation.  Theorem 5.2 proves gradient-flow
  trajectory preservation from an embedded initialization for a smooth
  nonincreasing loss.
- **Overlap:** its splitting map is the normalized positive-proportional object
  underlying K1 G1/G2; it makes functional/output preservation and continuous
  trajectory embedding strong ancestry rather than an isolated K1 mechanism.
- **Residual:** K1 uses biased finite-width squared-loss regression, exact
  discrete per-sample ordered SGD, a positive-risk periodic orbit, and a
  tangent quotient Floquet audit.  The source does not supply the open tube or
  native order-induced gate specialization.
- **Collision status:** strong structural overlap, not a verified direct full
  target collision.

### K1-N02 — Wu and Su (2023), dynamical stability of SGD

- **Full text:** https://proceedings.mlr.press/v202/wu23r/wu23r.pdf
- **Exact theorem fields:** Definition 3.1 studies second-moment stability of
  linearized iid single-sample SGD near a global minimum; Proposition 3.2 gives
  the necessary trace-Fisher bound `Tr G(theta*) <= 2/eta`.
- **Overlap:** formalizes that a stability claim must specify the perturbation
  space and dynamics rather than read a full spectral radius naively.
- **Residual:** global minima, iid sampling, and sharpness/generalization differ
  from K1's deterministic periodic positive-risk orbit, symmetry quotient, and
  function-collapse consequence.
- **Collision status:** stability ancestor, not a direct collision.

### K1-N03 — Pashakhanloo and Koulakov (2023), tangent/normal drift

- **Full text:** https://proceedings.mlr.press/v202/pashakhanloo23a/pashakhanloo23a.pdf
- **Exact theorem fields:** a two-layer linear network with regularization has
  a minimum-loss manifold; the analysis decomposes stochastic deviations into
  bounded normal fluctuations and tangent diffusion, with Lemma 2.2 describing
  its tangent space.
- **Overlap:** closest methodological source for refusing to treat a tangent
  neutral direction as normal instability and for retaining tangent/normal
  coupling.
- **Residual:** linear network, stochastic noise, minimum-loss manifold and
  diffusion differ from K1's ReLU branch, positive-loss periodic family,
  deterministic order, and quotient Floquet certificate.
- **Collision status:** geometric method ancestor, not a direct collision.

## Mandatory rechecked primary sources

### K1-R01/R02 — Tian (2017, 2020)

Population teacher--student ReLU gradient symmetry breaking and an
observer/activation-region specialization implication.  Neither theorem uses a
deterministic periodic sample order or a positive-proportional normal quotient.

### K1-R03 — Arjevani--Field symmetry lineage

Permutation representations, isotypic Hessian blocks, least symmetry breaking,
and width-induced standard-representation saddles strongly overlap K1's
symmetry decomposition.  They are static/population landscape results, not the
ordered sample-map periodic quotient/tube statement.

### K1-R04 — Du, Hu and Lee (2018)

Homogeneous gradient dynamics preserve balance relations.  This is a close
ancestor for scaling modes but does not give the positive-proportional
per-sample discrete quotient or native curriculum lift.

### K1-R05 — Jarvis et al. (2025)

Feature-learning dynamics reduce to fixed/copied gates in structured tasks.
This strengthens K1's anti-reduction gate: the present certified quotient is
entirely reproduced after gates are fixed.

### K1-R06 — Tinaz, Xie and Soltanolkotabi (2026)

Both layers of a ReLU network align and recover a linear Gaussian target under
full-batch GD and signed random initialization.  It supplies a current native
feature-learning baseline but no ordered positive-risk periodic family or
same-tube gate split.

### K1-R07 — Schechtman and Schreuder (2025)

Normalized constant-step (stochastic) subgradient dynamics for homogeneous
classification networks converge toward critical sets of normalized margin
under late-stage assumptions.  Bias-free classification, margin dynamics and
critical-set convergence differ from the frozen squared-loss periodic object.

## Evidence statement

The ledger records theorem ancestry and residual fields.  Absence of a direct
collision confers no novelty, priority, allocation, or survival credit.

