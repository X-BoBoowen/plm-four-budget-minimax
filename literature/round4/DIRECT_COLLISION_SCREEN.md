# Phase 1R4A Cheap Direct-Collision Screen

This screen compares exact objects before any proof-kernel authorization.  It
is deliberately cheaper than the mandatory post-`SIGNAL` S1 lineage audit.

## R4-O01 — persistent second-moment precision necessity

### Required coverage

- **Synonym formulation 1:** optimizer-specific search for Adam/AdamW,
  persistent state, second moment, floating-point/mantissa, necessity and
  iteration-level convergence.
- **Synonym formulation 2:** resource/converse search for bit precision,
  recursive state, finite-precision dynamics and terminal stationarity.
- **Closest recent full-text theorem:** Tang--Li--Zou, Theorem 4.5.  It gives a
  sufficient quantized-Adam stationarity guarantee and a specialization with
  `q_V=O(T^-2)`; the paper contains no necessity theorem at that locus.
- **Strongest near-collision:** Gupta et al., Theorem 1, lower-bounds a one-step
  AdamW update discrepancy under 8-bit linear block quantization; Theorems 2--3
  upper-bound one-step discrepancy for momentum SGD and Muon.
- **Backward mathematical ancestor:** Mayekar--Tyagi's bit-constrained gradient
  oracle lower bounds and fixed-length quantizers.  The persistent optimizer
  state is not their channel.
- **2025--2026 current:** Kim's B-bit stochastic-gradient transcript converse,
  M+Adam's master-weight rounding obstruction, MuonQ and Full-Stack FP4
  engineering results.  None shares the frozen state-only access and target.
- **Adjacent mathematical community:** communication-constrained estimation /
  rate-distortion lower bounds; these constrain information arriving through
  quantized oracle messages, not deterministic rounding of a known recursive
  second-moment state.

### Seven-field comparison

| Field | R4-O01 | Tang et al. 2026 | Gupta et al. 2026 | Mayekar--Tyagi / Kim |
|---|---|---|---|---|
| Input | explicit constant-size rational finite-sum objective | stochastic smooth nonconvex objective | one gradient/state tensor or LLM training workload | unknown objective through stochastic first-order oracle |
| Access | exact objective gradients, weights and first moment; only stored `v_t` is rounded | all weights, gradients and states can have relative quantization error | quantize AdamW/Muon state by max-abs 8-bit blocks | encoder exposes only a B-bit gradient description |
| Assumptions | deterministic full update; no under/overflow; fixed binary mantissa rule | smoothness, bounded gradients/variance, relative-error model and schedules | distributional coordinate-mass or singular-value conditions; per-step analysis | stochastic oracle and bounded/Gaussian noise models |
| Quantifiers | existence of a fixed-dimensional family on which sublogarithmic mantissa fails for arbitrarily large horizons | for objectives satisfying assumptions, chosen precision scalings suffice | for a step/state satisfying conditions, update error is lower/upper bounded | minimax over algorithms and oracle families |
| Target | horizon statistic `S_T=(T^-1 sum ||grad F(w_t)||^2)^(1/2)` versus full precision | expected stationarity rate | one-step parameter-update discrepancy / empirical loss | optimization error under transcript-bit budget |
| Guarantee | possible necessity boundary for **persistent second-moment** precision | achievability upper bound | local distortion bound | information-theoretic oracle lower bound |
| Finite object | `d<=2`, `m<=4` finite-sum quadratic family and exact rounded state recursion | arbitrary-dimensional stochastic process | tensor/vector step; large models empirically | d-dimensional Gaussian/convex oracle family |

**Verdict:** `QUALIFIED NONCOLLISION — DENSE COLLISION NEIGHBORHOOD`.
The distinction is target- and access-level, not a search non-hit.  A future
kernel must fail immediately if its witness is only Gupta et al.'s one-step
distortion repeated in words, only a generic bit-oracle lower bound, or only a
master-weight rounding stall.

## Closed-card exact collisions

| Object | Existing result | Input/access match | Target/guarantee match | Finite object match | Screen verdict |
|---|---|---|---|---|---|
| R4-O02 | Baek--Song--Yun, ICLR 2026; Zhang--Zou--Cao, NeurIPS 2024 | same explicit separable dataset and full/incremental Adam recursions | same batch-dependent asymptotic margin geometry; concrete `l2` versus `l_inf` regimes | finite linear classification datasets | `DIRECT COLLISION` |
| R4-O03 | Chen et al., ICLR 2026, Theorem 4 | same finite graphs, GCN rule and source--target Jacobian | same claim that severe oversquashing need not imply negative curvature, across eight curvature definitions | explicit `G^c_{n,m}` graph family | `DIRECT COLLISION` |
| R4-O04 | Black et al., ICML 2023, Theorem 3.3 and Corollary 3.6 | same finite graph, normalized message passing and observable graph Laplacian | same effective-resistance control of pairwise/global Jacobian sensitivity | finite non-bipartite graphs and exact matrices | `DIRECT COLLISION` |
| R4-O05 | Bartolucci et al., NeurIPS 2023, Definitions 3.1/3.3/3.4 and Example 3.2 | same sampled functions, frame analysis/synthesis and discrete operator maps | same aliasing/representation-equivalence certificate across resolutions | finite/bandlimited sampling systems including squaring witness | `DIRECT COLLISION` |
| R4-O06 | Subedi--Tewari, 2025, Theorems 1--2 | same sampled training pairs, DFT estimator, grid `N` and cutoff `K` | same separation and upper/lower control of statistical, discretization and truncation contributions | Fourier-linear operator class on a finite grid | `DIRECT COLLISION` |

Furuya et al.'s no-go/strong-monotonicity theorems, Gao et al.'s DME result,
Di Giovanni et al.'s width--depth--topology bounds and Kemper et al.'s MPC were
also checked to ensure that none of the closed formulations could be rescued by
renaming its controlling quantity.  No replacement object was generated.

