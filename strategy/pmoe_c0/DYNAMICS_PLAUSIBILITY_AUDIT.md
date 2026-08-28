# PMOE-C0 Dynamics-Plausibility Audit

## 1. Symmetry

The router and expert initializations are exchangeable across experts
(Equations (7)--(8)); the fixed Gaussian output weights and independent hidden
weights break realized symmetry but not distributional permutation symmetry.
Assumption 4.4 only asks for an expert for each class, so label/expert
permutations and expert swapping are harmless to its literal statement.

What is not harmless is starvation. Under Equation (26), router updates are
formed from currently selected patches and current expert outputs. A weak or
wrong early specialization can reinforce the selected set. Fixed Gaussian
output weights are almost surely nonzero, but arbitrarily weak or adverse
initial task alignments have positive probability. The source has no theorem
excluding persistent wrong specialization or starvation for joint SGD.

## 2. Hard routing geometry

`J_s(w_s,x)` is constant on open score-order cells and changes on hyperplanes
`<w_s,x^(i)-x^(j)>=0`. Within a cell the intended softmax gate is smooth; the
full update is only piecewise smooth. The source gives no tie rule, so the map
is undefined as a single-valued algorithm on cell boundaries.

Equation (26) contains only selected-patch indices. If the discriminative
patch is absent, it contributes no direct expert-specific term. The router can
still move through correlations with selected irrelevant patches, but the
source's inner-product separation assumptions alone do not fix the sign of
that indirect motion. ReLU neurons that are inactive on all selected patches
give no expert signal for that sample. Large width makes complete expert death
unlikely in favorable regimes; it does not create a source theorem that the
router recovers an omitted discriminative patch.

## 3. Joint router--expert coupling

The router-gradient sign in Equation (26) depends on current ReLU activations,
fixed output signs, the logistic residual, and current gates. Informative
router drift therefore depends on expert state. Conversely, Appendix H's
expert pseudo-gradient lower bounds use routing probabilities and gates. This
is a circular bootstrap:

`expert differentiation -> informative router drift -> discriminative routing -> expert growth`.

Chen et al. (2022) resolves an analogous circle in a different top-1
sample-wise MoE by noisy exploration, normalized expert GD, and a staged proof.
Kawata et al. (2025) explicitly trains experts and router in separate phases.
Liao and Kyrillidis (2025) handles joint population gradient flow for a smooth
student--teacher model. None supplies a common potential for the source-native
patch selector and Algorithm 2.

A single joint potential could in principle unite entry and invariance, but no
such potential is source-backed here. Its existence cannot be assumed for an
allocation decision.

## 4. Universal-input issue

Assumption 4.4 quantifies over every population input, including continuous
irrelevant-pattern balls, whereas Algorithm 2 sees finitely many sampled
tuples. A finite-sample trajectory can be lifted uniformly only after a
strict routing margin and a Lipschitz/covering or equivalent geometric
argument. Assumption 4.4 gives only a weak maximum and no margin. Thus the
finite-training-to-population lift is not a routine consequence of a pointwise
drift calculation; on the current dependency graph it is an independent
uniform-geometry bridge.

## 5. Plausibility verdict

The source-native recovery mechanism is mathematically plausible in favorable
regions but not established by the source assumptions. Symmetry alone does not
kill the existential claim; hard-selection starvation, circular
router--expert dependence, absence of a margin, and the universal-input
quantifier prevent treating the open assumption as a single routine dynamics
lemma.

