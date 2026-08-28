# Native Object Card — R8-O07

1. **Object ID.** `R8-O07`.
2. **Source-supported ML problem.** Choose a quantized version of a fixed pretrained network from a bounded unlabeled calibration sample while controlling function/loss degradation on future draws from the declared deployment distribution.
3. **Verified phenomenon/decision.** D04-S01 gives a data-dependent GPFQ procedure and high-probability single-layer calibration-matrix preactivation bounds; practical PTQ uses a small calibration set, while future deployment inputs are unavailable.
4. **Source and exact locus.** `R8-D04-S01`, pp.2–5 GPFQ/Algorithm 1, p.6 Theorem 3.1 and subsequent input-distribution corollaries; D04-S02 Sections 2/4/5 only as a nonnative data-free comparison.
5. **Why ICLR should care.** Calibration-only PTQ is a common deployment interface, but minimizing a small-sample activation proxy need not certify downstream behavior of the compressed model.
6. **Native learner/system.** A static post-training quantizer operating on a fixed checkpoint/architecture without retraining.
7. **Inputs.** Full-precision weights/architecture; finite unlabeled calibration inputs; allowed finite quantization alphabet/family; declared layerwise objective and computational budget.
8. **Outputs/actions.** Quantized weights/scales (and declared static activation parameters) defining a compressed predictor.
9. **Feedback.** During calibration, the quantizer can run the fixed full-precision and partially quantized networks on calibration inputs and observe activations/proxy losses; after output, no deployment/test feedback is available.
10. **Unavailable information.** Full training data/trajectory, future deployment inputs, test labels/loss, oracle bit allocation, retraining and exhaustive deployment sweep.
11. **Target risk/utility.** Expected function discrepancy or declared prediction-loss increase between full-precision and quantized predictors on a future draw from the stated deployment distribution.
12. **Randomness.** Calibration sample, deployment sample and quantizer randomization if any; fixed pretrained weights are conditioned upon.
13. **Interaction order.** Freeze model/distribution class/quantization family; draw calibration sample; quantizer adaptively computes allowed activations and outputs one checkpoint; independently draw deployment input for evaluation.
14. **Dimensions/types.** Finite depth `L`, layer widths, parameter count and calibration size `m`; weights/activations real; alphabet finite; input domain source-declared; output function finite-dimensional.
15. **Asymptotic axes.** Calibration size, widths/depth, parameter count, alphabet resolution and confidence may scale; checkpoint, access and deployment distribution relation are declared before calibration.
16. **Compute/oracle model.** Forward passes and polynomial-time arithmetic on checkpoint/calibration activations; no labels, training, future-data, population-risk or exhaustive bit-allocation oracle.
17. **Assumptions.** Calibration and deployment draws are i.i.d. from the same declared distribution; bounded/sub-Gaussian inputs or loss and fixed checkpoint; quantizer family/algorithm declared. Distribution shift is outside this Object and cannot be silently added.
18. **Historical eight-axis map.** ML problem: calibration-only static PTQ; input: checkpoint plus calibration sample; unavailable: training/test/deployment sweep; target: future compression degradation; object: data-dependent quantized function; exact uncertainty: `not yet extracted`; falsifier: fixed-model calibration/deployment sample type; closest community: PTQ approximation/generalization and compression. It differs from optimizer-state precision `HX-038` and PEFT allocation `HX-020` in feedback, target and no-training order.
19. **Closest-theorem field map.** D04-S01 Theorem 3.1 controls `||Xw-Xq||` on random calibration/data columns for a single layer; the target here is a future-draw function/loss quantity after a data-dependent multilayer procedure. D04-S02 removes calibration instead of providing this lift.
20. **Direct-collision result.** Calibration-matrix preactivation control is occupied. No direct same-access future-risk statement was certified in the frozen screen; absence gives zero novelty credit.
21. **Potential source-native falsifier exists?** `YES` — a fixed checkpoint, declared input distribution and finite calibration-sample type can compare calibration proxy with future function loss; no model/distribution is constructed.
22. **Earliest fatal gate.** `NONE FOUND IN PASS 2`.
23. **Evidence confidence.** Native PTQ interface and source bound: `HIGH`; multilayer/future-risk residual: `MEDIUM`; standardness/collision completeness and ICLR floor: `LOW`.
24. **Object disposition.** `OBJECT-VALID — FREEZE FOR PASS 3`.
