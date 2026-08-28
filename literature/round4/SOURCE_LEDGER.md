# Phase 1R4A Source Ledger

**Scope:** cheap exact-object screening in the three frozen Round-4 clusters.
This is not the post-`SIGNAL` S1 theorem-lineage audit.  `Full text` means that
the paper PDF and the cited theorem/definition locus were inspected; it does
not mean that every appendix proof was rederived.

## Cluster A — adaptive optimizer state dynamics

| ID | Source and status | Full text | Decisive locus | Intake use |
|---|---|---:|---|---|
| A01 | Zhao, Cheng, Masarczyk, Lucchi, *Optimizer Choice Matters for the Emergence of Neural Collapse*, ICLR 2026 poster, [OpenReview](https://openreview.net/forum?id=9EPYWJrib1) | yes | Proposition 2.1; Theorems 3.1--3.4 distinguish SGD/SignGD and coupled/decoupled decay through NC0 | Directly saturates a generic coupled-versus-decoupled neural-collapse object; establishes that update implementation can change a native terminal geometry. |
| A02 | Tang, Li, Zou, *A Convergence Analysis of Adaptive Optimizers under Floating-point Quantization*, ICLR 2026 poster, [arXiv:2510.21314](https://arxiv.org/abs/2510.21314) | yes | Assumption 3.1; Algorithms 1--3; Theorems 4.5--4.6. Adam requires the sufficient scalings `q_V,q_W=O(T^-2)` and `q_G,q_M=O(T^-1)` in the displayed specialization; Muon uses `O(T^-1/2)` errors | Closest convergence theorem to R4-O01. It is an achievability statement, not a second-moment-only necessity result. |
| A03 | Baek, Song, Yun, *Implicit Bias of Per-sample Adam on Separable Data*, ICLR 2026 poster, [OpenReview](https://openreview.net/forum?id=LJdAdCo3BN) | yes | Main incremental-Adam result and fixed-point characterization: per-sample Adam can have data-dependent Mahalanobis bias and can realize the `l2` margin; Signum retains the `l_inf` bias | Direct collision for R4-O02. Earlier workshop version was not treated as the final status. |
| A04 | Zhang, Zou, Cao, *The Implicit Bias of Adam on Separable Data*, NeurIPS 2024, [proceedings PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/2ac79356a03fe5e9250e5e77ebc76e6e-Paper-Conference.pdf) | yes | Theorem 4.5 and Corollaries 4.6--4.7: full-batch Adam without the stability constant converges in direction to the maximum `l_inf`-margin solution | Mathematical ancestor and full-batch side of R4-O02. |
| A05 | Gupta et al., *Effective Quantization of Muon Optimizer States*, accepted ICLR 2026 SPOT / arXiv preprint lineage, [arXiv:2509.23106](https://arxiv.org/abs/2509.23106) | yes | Theorem 1: a one-step AdamW update discrepancy can be unbounded under linear state quantization; Theorems 2--3 give one-step bounds for momentum SGD and Muon (the latter conditioned on singular value) | Strongest near-collision for R4-O01. Target is one-step update discrepancy under blockwise integer quantization, not iteration-level stationarity or mantissa necessity. |
| A06 | Li, Chen, Zhu, *Memory Efficient Optimizers with 4-bit States*, NeurIPS 2023 spotlight, [OpenReview](https://openreview.net/forum?id=nN8TnHB5nw) | yes | Second-moment zero-point analysis and 4-bit block quantizer | Verifies the native implementation problem; provides no convergence necessity theorem. |
| A07 | Mayekar, Tyagi, *RATQ: A Universal Fixed-Length Quantizer for Stochastic Optimization*, AISTATS 2020, [PMLR](https://proceedings.mlr.press/v108/mayekar20a.html) | yes | Bit-constrained stochastic first-order oracle; lower bounds and near-matching gradient quantizers | Direct mathematical ancestor in communication-constrained optimization; quantizes oracle outputs, not persistent Adam state. |
| A08 | Kim, *Information-Theoretic Lower Bounds for Bit-Constrained Stochastic Optimization via a Reduction to Compressed Gaussian Mean Estimation*, 2026 preprint, [arXiv:2606.00703](https://arxiv.org/abs/2606.00703) | yes | Definition 1; Lemma 1; Theorems 1--3: `TB=Omega(d)` and product-form lower bounds for a B-bit gradient transcript | 2026 current lower-bound neighbor. It deliberately does not model an optimizer's recursive second-moment buffer. |
| A09 | Liang et al., *M+Adam: Low-Precision Training via Additive--Multiplicative Optimization*, 2026 preprint, [arXiv:2607.10611](https://arxiv.org/abs/2607.10611) | abstract and theorem summary | Low-precision master-weight stalling and monotone descent of the proposed hybrid update | Current-preprint check. Its obstruction is weight-update rounding, not isolated optimizer-state rounding. Nondecisive for R4-O01. |

## Cluster B — GNN oversquashing and structural bottlenecks

| ID | Source and status | Full text | Decisive locus | Intake use |
|---|---|---:|---|---|
| B01 | Chen et al., *Rethinking the Gold Standard: Why Discrete Curvature Fails to Fully Capture Over-squashing in GNNs?*, ICLR 2026 poster, [OpenReview](https://openreview.net/forum?id=QYtmqCoilk) | yes | Theorem 4 constructs `G^c_{n,m}` with severe source--target Jacobian attenuation while eight discrete curvatures can remain positive | Direct collision for R4-O03; negative curvature is not necessary. |
| B02 | Di Giovanni et al., *On Over-Squashing in Message Passing Neural Networks: The Impact of Width, Depth, and Topology*, TMLR 2023 / [arXiv:2302.02941](https://arxiv.org/abs/2302.02941) | yes | Theorem 3.2 gives the width/model-times-walk sensitivity bound; Theorem 4.1 treats distant nodes; Theorem 4.2 gives a depth-induced vanishing-gradient regime | Establishes that width, depth and topology already enter the native Jacobian object jointly. |
| B03 | Black et al., *Understanding Oversquashing in GNNs through the Lens of Effective Resistance*, ICML 2023, [PMLR PDF](https://proceedings.mlr.press/v202/black23a/black23a.pdf) | yes | Lemma 3.2 and Theorem 3.3 upper-bound pairwise Jacobian sensitivity using powers of normalized adjacency and effective resistance; Corollary 3.6 aggregates it | Direct collision for R4-O04. |
| B04 | Kemper, Wollschlaeger, Guennemann, *What Expressivity Theory Misses: Message Passing Complexity for GNNs*, NeurIPS 2025, [arXiv:2509.01254](https://arxiv.org/abs/2509.01254) | yes | Definition 4.5; Theorem 4.6; Lemma C.10 lower-bounds task-conditioned MPC by negative log random-walk probability | 2025 task-specific neighbor that further saturates a generic “new propagation proxy” intake. |
| B05 | You, Zheng, Cartlidge, *How Wide and How Deep? A Channel-Capacity-Constrained Estimation for GNNs*, AAAI 2026 | metadata/abstract only | Channel-capacity framing of depth, width, propagation and graph structure | Nondecisive because a stable full-text theorem locus was unavailable; no object was parked on this source because B02--B04 already decide the screened formulations. |

## Cluster C — neural-operator discretization boundaries

| ID | Source and status | Full text | Decisive locus | Intake use |
|---|---|---:|---|---|
| C01 | Bartolucci et al., *Representation Equivalent Neural Operators: a Framework for Alias-free Operator Learning*, NeurIPS 2023, [proceedings PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/dc35c593e61f6df62db541b976d09dcf-Paper-Conference.pdf) | yes | Definitions 3.1, 3.3 and 3.4 formalize operator aliasing, cross-representation error and ReNO; Example 3.2 gives the squaring/bandwidth witness | Direct collision for R4-O05. |
| C02 | Furuya et al., *Can Neural Operators Always Be Continuously Discretized?*, NeurIPS 2024, [proceedings PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/b31f6d65f2584b3c4347148db36fe07f-Paper-Conference.pdf) | yes | Theorem 2 is the no-go functor for general diffeomorphisms; Theorem 3 gives a continuous discretization functor for strongly monotone neural-operator layers; Theorem 4 treats bilipschitz layers through a structured representation | Saturates a generic positive/no-go boundary based on monotonicity, invertibility or orientation. |
| C03 | Gao et al., *Discretization-invariance? On the Discretization Mismatch Errors in Neural Operators*, ICLR 2025, [proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/313829757739365201b5adb3a1cbd9bd-Paper-Conference.pdf) | yes | Definitions 4.2--4.3; Proposition 4.4: cross-resolution mismatch can accumulate with resolution, depth and activation Lipschitz scale; CROP is the constructive response | Confirms that parameter sharing does not by itself settle cross-resolution error. |
| C04 | Lanthaler, Stuart, Trautner, *Discretization Error of Fourier Neural Operators*, 2025 revision of 2024 preprint, [arXiv:2405.02221](https://arxiv.org/abs/2405.02221) | yes | Assumptions 3.1; Theorems 3.2--3.3 give `N^-s` discrete and continuum error rates for fixed FNO layers under Sobolev regularity | Full-text forward error theorem and ancestor for grid-error questions. |
| C05 | Subedi, Tewari, *Controlling Statistical, Discretization, and Truncation Errors in Learning Fourier Linear Operators*, 2025 preprint, [arXiv:2408.09004](https://arxiv.org/abs/2408.09004) | yes | Theorems 1--2: nonasymptotic upper and lower excess-risk contributions in sample count `n`, grid size `N`, and Fourier cutoff `K` | Direct collision for R4-O06 at the screened linear-Fourier object. |
| C06 | Reinhardt, Wang, Zech, *Statistical Learning Theory for Neural Operators*, JMLR 2026, [JMLR](https://jmlr.org/beta/papers/v27/25-0543.html) | yes | General ERM convergence over compact operator classes; FrameNet sample-rate specialization for holomorphic targets | 2026 statistical-learning neighbor; not an exact discretization-coupling theorem. |
| C07 | Bendahi et al., *Stability and Discretization Error of State Space Model Neural Operators*, 2026 preprint, [arXiv:2605.18905](https://arxiv.org/abs/2605.18905) | abstract only | Stability/discretization bounds for SS-NO and FNO | Current-preprint coverage only; nondecisive. |

## Coverage verdict

- **A:** dense but not saturated at R4-O01's exact target.  Full-text results
  cover sufficient convergence, one-step update distortion and general
  bit-oracle lower bounds; none inspected has the same isolated persistent
  second-moment access and iteration-level terminal stationarity target.
- **B:** saturated for the two natural intake formulations retained as cards:
  curvature necessity and resistance-controlled Jacobian sensitivity.
- **C:** saturated for alias-free representation equivalence and for additive
  statistical/discretization/truncation control in the Fourier-linear model.
  General nonlinear or PDE-specific speculation was not used to manufacture a
  replacement object.

## Phase 1R4B targeted update

| ID | Source and status | Full text | Decisive locus | Kernel use |
|---|---|---:|---|---|
| A10 | Benedek, Koren, Fried, *Gefen: Optimized Stochastic Optimizer*, arXiv:2606.13894v2, 12 July 2026, [arXiv](https://arxiv.org/abs/2606.13894) | yes | Theorems 4.1--4.2; Algorithm 1 | Current post-intake check. Gefen shares second-moment estimates within learned blocks and quantizes the first moment. It has no state-only mantissa/horizon necessity or stationarity lower result and is nondecisive for the frozen claim. |

Tang--Li--Zou and Gupta et al. were rechecked at the exact theorem loci listed
above; their identity/status fields remain unchanged.  The targeted search
found no exact-object collision.  This qualified non-hit is not used as
mathematical evidence.
