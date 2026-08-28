# SCIENTIFIC-RESET-R6 Frontier Frame

**Status:** frozen at `2026-08-12T12:31:15.2272774+08:00` before new R6 search.  
Each row is a scientific stratum, not a Program quota. A row may return empty.

## S1 — Search-policy feedback in inference-time scaling

- **Source-supported phenomenon:** verifier-guided or process-reward-guided search spends inference compute sequentially; pruning and expansion alter the genealogy and distribution of later candidates, so the native transcript is not an iid best-of-N sample.
- **Native algorithm/system:** bounded-width reasoning-tree search with a learned verifier and adaptive expansion/pruning.
- **Observable outcome:** answer success, verifier scores, node genealogy, expansion decisions, and compute used.
- **Allowed access:** prompt, generated prefixes, verifier outputs, search history, declared budget; no hidden correctness oracle.
- **Forbidden standard reduction:** iid order statistics, the G02 correlated-selector object, G08 recursive tail collapse, or the R5-P06 affine correctness recursion.
- **Potential ICLR-level theorem:** a native adaptive-dependence phase transition or a pair with identical verifier marginals but different search-policy success because feedback changes future proposals.

This replaces the historically closed generic “more verifier calls/best-of-N” object with search-policy feedback. A result that conditions on a fixed candidate pool is killed as reopening.

## S2 — Query-dependent KV-cache retention

- **Source-supported phenomenon:** bounded KV-cache methods retain a small subset of past tokens and often preserve benchmark quality, while success depends on which tokens future queries can retrieve rather than memory size alone.
- **Native algorithm/system:** causal transformer with online eviction/retention from its KV cache.
- **Observable outcome:** retained indices/keys/values, future attention queries, next-token or retrieval-task error, and peak cache size.
- **Allowed access:** past tokens, current hidden/query/key/value states, declared eviction rule, cache budget; no future-query oracle or full discarded history.
- **Forbidden standard reduction:** a direct indexing/streaming-sketch lower bound with no transformer-query consequence, positional aliasing, or generic softmax dilution.
- **Potential ICLR-level theorem:** task-specific necessary/sufficient retention boundary or algorithm-specific memory lower bound separating equal-size caches by structured query access.

## S3 — Learned state reuse in transformer compositional generalization

- **Source-supported phenomenon:** transformers can learn algorithmic reasoning rules that generalize in length under structural conditions, yet equivalent training fit or static attention summaries need not determine extrapolation.
- **Native algorithm/system:** trained causal transformer executing a compositional task with reusable intermediate state.
- **Observable outcome:** task accuracy as depth/length grows, internal state reuse, and error propagation across composed steps.
- **Allowed access:** architecture, learned weights, prompts, activations, training distribution, and task outputs; no latent program oracle.
- **Forbidden standard reduction:** positional aliasing, universal minimal-history/trace, ordinary softmax dilution, or a fixed-feature/NTK explanation.
- **Potential ICLR-level theorem:** surrogate-insufficiency characterization in which matched kernels/spectra/training risks yield different length extrapolation through a native state-reuse invariant.

## S4 — Nonlinear feature formation under data order or mixture schedule

- **Source-supported phenomenon:** curricula and data-mixture schedules change optimization trajectories and downstream behavior even when the final multiset of examples is fixed; modern pretraining studies report schedule-dependent learning dynamics.
- **Native algorithm/system:** SGD or gradient flow in a feature-learning neural model with evolving representation, under two schedules of the same data multiset/mixture mass.
- **Observable outcome:** learned representation, task risk, feature alignment, and schedule/path transcript.
- **Allowed access:** ordered data stream, network state/gradients, labels and declared optimizer; no population-optimum or latent-feature oracle.
- **Forbidden standard reduction:** quadratic matrix products, affine commutators, fixed-feature kernels, or a learning-rate time rescaling.
- **Potential ICLR-level theorem:** a path-dependent representation-formation boundary with matched static risk/Hessian/moments but provably different feature creation.

## S5 — Conditioning feedback in guided generative dynamics

- **Source-supported phenomenon:** classifier-free and related guidance improve conditional fidelity while excessive guidance distorts diversity or rare modes; the conditioning term acts repeatedly along the sampling path.
- **Native algorithm/system:** a declared diffusion/flow sampler with conditional/unconditional vector fields combined by a guidance schedule.
- **Observable outcome:** terminal conditional law, mode weights, pathwise guidance work, and conditional fidelity/diversity.
- **Allowed access:** trained conditional/unconditional fields, sampler trajectory, time schedule and generated samples; no true score or component labels at inference.
- **Forbidden standard reduction:** DSSI/mixture-weight score sensitivity, diffusion-versus-flow normalization, a global score-error bound, or textbook local ODE bifurcation.
- **Potential ICLR-level theorem:** a path-dependent rare-mode distortion characterization where matched local/global field-error surrogates do not determine native guided output.

## S6 — Discrete module composition under activation-dependent interference

- **Source-supported phenomenon:** model/adapter composition can preserve some capabilities and destroy others; interference depends on module interaction and activation context, not only parameter distance.
- **Native algorithm/system:** frozen base network with two or more independently trained adapters/modules and a declared discrete composition or selection rule.
- **Observable outcome:** composed-task risk, module activations/selections, and interference relative to individual modules.
- **Allowed access:** checkpoints/adapters, unlabeled or labeled calibration inputs if declared, activations, and composition outputs; no hidden optimal permutation or downstream-risk oracle.
- **Forbidden standard reduction:** linear low-rank matrix factorization, task-vector arithmetic alone, standard spectral alignment, pMoE routing proxy, or function-calibrated merging already closed in R6-RS06.
- **Potential ICLR-level theorem:** discrete composition impossibility/positive boundary with matched parameter spectra or static calibration risk but different activation-dependent composition behavior.

## Cross-stratum non-overlap

S1 concerns adaptive proposal feedback; S2 structured online memory; S3 learned reusable computation; S4 optimizer--data feature creation; S5 conditioning feedback along a generative path; S6 discrete composition of trained modules. Sharing “path dependence” is insufficient for identity: native transcript, intervention, target, and nonreducibility witness must remain distinct.

