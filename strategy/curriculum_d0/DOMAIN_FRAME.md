# CURRICULUM-D0 Domain Frame

**Frozen:** `2026-08-12T13:10:47.5695460+08:00`.

## Scientific question

For two-layer ReLU networks trained by per-example gradient updates on equal data multisets, when does curriculum order alter activation accessibility, learned representation, terminal risk, margin, or reachability of a zero-loss basin? The required residue must go beyond branch-map composition.

## Allowed envelope family before selection

`f_theta(x)=sum_{j=1}^m a_j sigma(w_j^T x+b_j)` on a finite rational dataset, with either squared or logistic loss selected once, explicit trainable/frozen parameter blocks, explicit zero convention, fixed step size or frozen schedule, and curricula represented by index sequences with identical multisets. Dimensions `d=1,2`, widths `m=1,2,3`, datasets `n=2,3,4`, one pass and at least two epochs must be probe-accessible.

## Required phenomena

Activation cells; gate crossings; dead/revived neurons; neuron permutation symmetry; nonidentical and identical neurons; zero/nonzero bias; separable/nonseparable data; exact learning-rate boundaries; sample permutations; representation and function-level terminal outcomes.

## Exclusions

Fixed features, convex/quadratic matrix-product main results, NTK/lazy main results, Adam, LLM curriculum, data selection, active learning, broad generalization, large experiments, neuron labels, a general-position deletion of symmetry, or random-initialization diversity used merely to repair R6-P04.

## Frozen competitors

- `F1`: exact curriculum equivalence/commutator decomposition with gate-event residue;
- `F2`: finite, noncircular activation-access reachability boundary;
- `F3`: coupled width/symmetry/curriculum boundary.

No fourth competitor or merged hybrid is permitted.

