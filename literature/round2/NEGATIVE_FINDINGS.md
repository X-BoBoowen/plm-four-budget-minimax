# Round 2 Negative Findings

Rejected records remain mapping evidence and are not added to
`KILLED_IDEAS.md`.

## Closed or rejected fronts

### N-R2-01 — unified long-context failure theory

- **Closed claim:** one small causal benchmark can explain length
  generalization across attention and recurrent architectures.
- **Reason:** dependency sparsity, attention dilution, position shift and state
  coverage already have adjacent theories.  A cross-family result plus credible
  natural-context validation are independent breakthroughs.
- **Gate:** double breakthrough and paper floor.

### N-R2-02 — generic routing statistic as expert importance

- **Closed claim:** utilization, routing weight or activation norm generically
  predicts pruning impact.
- **Reason:** Engmann et al. provide a direct high-redundancy counterexample;
  Yoon et al. show token-conditional counterfactual route failures.
- **Gate:** collision.  Only the narrower redundancy/balance boundary remains.

### N-R2-03 — final-model-only retrain-equivalent unlearning

- **Closed claim:** final parameters plus forget gradients universally suffice
  after multistage training.
- **Reason:** Yu et al. directly establish path-oblivious failure; Block et al.
  close broad loss-gradient behavior in interpolating models.
- **Gate:** collision/interface.  R2-G02 studies an explicit history interface instead.

### N-R2-04 — black-box natural-record membership certificate

- **Closed claim:** bounded ordinary black-box access soundly proves that a
  natural record was in an unknown training corpus.
- **Reason:** the learner lacks a native null sampler/counterfactual training
  distribution.  Existing 2025 impossibility/poisoning results make the basic
  direction non-distinct.  Canaries obtain labels by intervention and do not repair it.
- **Gate:** hidden oracle and direct collision.

### N-R2-05 — oracle-free joint LoRA rank/bit/sparsity allocation

- **Closed claim:** spectra alone select a downstream- and hardware-optimal
  configuration.
- **Reason:** the target label is the full fine-tuning/timing sweep.  Connecting
  approximation theory to unseen task loss and hardware latency adds a second breakthrough.
- **Gate:** hidden oracle, double breakthrough and compute-dependent paper floor.

### N-R2-06 — identify the learned algorithm from systematic generalization

- **Closed claim:** behavioral size/range extrapolation identifies which
  algorithm a neural reasoner implements.
- **Reason:** many latent implementations are behaviorally equivalent; a
  representation/equivalence theorem or hidden trace oracle is required, while
  benchmark/range failures are already documented.
- **Gate:** unobservable primitive and double breakthrough.

### N-R2-07 — cross-run SAE feature identity plus causal circuits

- **Closed claim:** a new similarity score simultaneously identifies the same
  feature across runs and preserves downstream circuit meaning.
- **Reason:** the equivalence relation is the missing object, and causal-circuit
  preservation is a second independent result; identifiability/evaluation work
  already occupies simpler formulations.
- **Gate:** double breakthrough and collision.

### N-R2-08 — parameter-portrait characterization of TTA success

- **Closed claim:** Euclidean parameter-path geometry characterizes helpful TTA.
- **Reason:** function-preserving reparameterizations change the portrait.  A
  coordinate-invariant replacement plus superiority over risk monitors would be
  two independent contributions.  A reparameterization counterexample alone is
  below paper floor.
- **Gate:** paper floor and double breakthrough.

### N-R2-09 — exact/query-efficient parallel masked decoding gap

- **Closed claim:** characterize safe parallel unmasking from conditional-
  marginal queries using a new finite random-walk or dependency object.
- **Reason:** 2025--2026 work already covers adaptive token ordering, entropy-
  bounded unmasking, conditional-independence tests, dependency-guided bounds,
  autospeculation query complexity and exact random-walk sandboxes.
- **Gate:** prior-work collision.  The cleanest first obligation is specifically occupied.

### N-R2-10 — generic data-mixture or tokenization law

- **Closed claim:** another static mixture law or tokenizer-consistency theorem
  without a new dynamic distinction.
- **Reason:** ICLR/NeurIPS 2025 already supply mixing laws and scaling regimes;
  ICLR 2025 supplies tokenization consistency and exact byte-level correction.
- **Gate:** collision; large-scale mixture optimization would also violate compute realism.

## Adverse-evidence lessons

1. A native interface can still be fully occupied (F09).
2. A strong phenomenon can still lack a learner-accessible null (F04).
3. A CPU toy can still be below the paper floor (F01, F07, F08).
4. A practical design space can hide its labels in an exhaustive sweep (F05).
5. An impossibility base case does not by itself create a characterization
   program; R2-G02 survives only conditionally as a strict information hierarchy.

No rejected front was replaced to preserve the target gap count.
