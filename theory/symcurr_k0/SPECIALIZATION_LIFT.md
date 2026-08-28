# Specialization lift audit

## Frozen functional criterion

Neuron `j` is represented by its dataset contribution vector
`v_j=(a_j ReLU(w_j^T x_i+b_j))_i`.  A state is specialized only if two nonzero
vectors are nonproportional, modulo every neuron permutation.  Exact tests
verify that this criterion distinguishes a two-sided feature pair from an
identical-neuron collapse and is invariant to swapping neuron labels.

## T4 execution result

No candidate passed the bad-curriculum full-stability gate, so positive
expansion into a purported good-curriculum basin stopped.  In particular, K0
has no certified object satisfying all of:

- a common open initialization set;
- forward invariance of a specialization region;
- asymptotic nonproportional neuron contribution vectors;
- a paired same-initialization comparison;
- a constant terminal-risk gap;
- a positive volume/probability bound under the frozen uniform box.

Heuristic positive-risk symmetric roots with transverse radii above one merely
show local departure.  They do not identify the destination, exclude parameter
rescaling/permutation, or prove lower risk.  The exact static specialization
state in validation is a definition test, not a reachable attractor.

## Open-set and probability verdict

The identical-neuron manifold itself has Lebesgue measure zero.  An open basin
could in principle converge to a nonhyperbolic symmetric orbit, but the exact
unit transverse multiplier makes such a claim depend on an unproved nonlinear
center contraction.  No itinerary-preserving radius or volume was certified;
hence no positive probability lower bound is reported.  Probability is
`ABSENT`, not zero by search.

**T4 result:** `NO CERTIFIED FUNCTIONAL SPECIALIZATION OR RISK CONSEQUENCE`.

