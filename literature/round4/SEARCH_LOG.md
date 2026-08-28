# Phase 1R4A Search Log

**Search date:** 2026-08-09 (Asia/Shanghai)  
**Protocol:** `strategy/phase1r4/INTAKE_PROTOCOL.md`, frozen before every query.  
**Boundary:** only Clusters A--C were queried.  Search non-hits are recorded as
qualified non-collision evidence, never as a novelty claim.

## Query families

### Cluster A

1. Current anchors and exact status:
   - `"Optimizer Choice Matters For The Emergence of Neural Collapse" ICLR 2026`
   - `"A Convergence Analysis of Adaptive Optimizers under Floating-point Quantization"`
   - `site:openreview.net implicit bias per-sample Adam separable data`
2. Batch/order and implicit bias:
   - `Adam batch order implicit bias separable data per-sample Signum 2025`
   - `incremental cyclic Adam max margin data-dependent Mahalanobis`
3. R4-O01 formulation family Q1 (algorithm-specific):
   - `Adam optimizer state quantization lower bound mantissa second moment necessity`
   - `second-moment quantization Adam lower bound finite precision recurrence`
4. R4-O01 formulation family Q2 (resource/converse):
   - `optimizer state precision necessity Adam convergence bits`
   - `mantissa Adam quantization necessary convergence`
5. Backward/adjacent communities:
   - `bit constrained stochastic optimization minimum precision gradient oracle`
   - `RATQ finite precision stochastic optimization lower bound`
6. 2025--2026 forward/current:
   - `Effective Quantization of Muon Optimizer States theorem Adam unbounded error`
   - `M+Adam low precision stalling monotone descent`
   - `MuonQ optimizer state directional quantization 2026`

The exact title/status sweep also found a withdrawn 2026 ultra-low-bit
optimizer submission and current engineering papers.  They were not used as
decisive evidence.  A search hit for “unbounded error” was traced to Gupta et
al.'s **one-step update discrepancy**, preventing it from being silently
misreported as an iteration-level convergence lower bound.

### Cluster B

1. Curvature necessity:
   - `discrete curvature fails capture oversquashing ICLR 2026 theorem`
   - `positive curvature severe oversquashing counterexample graph`
2. Native sensitivity and topology:
   - `MPNN oversquashing width depth topology Jacobian theorem`
   - `effective resistance Jacobian sensitivity GNN theorem`
3. Communication/task-conditioned neighbors:
   - `message passing complexity task random walk probability oversquashing`
   - `GNN channel capacity width depth topology AAAI 2026`
4. Current 2025--2026:
   - `NeurIPS 2025 message passing complexity GNN oversquashing`
   - `2026 graph rewiring oversquashing hardness`

The curvature paper, Di Giovanni et al., Black et al. and Kemper et al. were
read at theorem/definition loci.  The AAAI 2026 channel-capacity item remained
metadata-only and therefore was not allowed to decide a card.

### Cluster C

1. Alias/representation anchors:
   - `Representation Equivalent Neural Operators alias free operator learning`
   - `operator aliasing representation equivalence sampling frame theorem`
2. Positive/no-go boundary:
   - `neural operators continuously discretized diffeomorphism no-go strongly monotone`
   - `bilipschitz neural operator continuous discretization orientation theorem`
3. Cross-resolution error:
   - `discretization mismatch error neural operator FNO aliasing cross resolution`
   - `FNO discretization error Sobolev N^-s theorem`
4. Statistical/discretization interaction:
   - `neural operator discretization statistical learning error decomposition sample complexity`
   - `Fourier linear operator statistical discretization truncation upper lower bound`
5. 2025--2026 forward/current:
   - `Statistical Learning Theory for Neural Operators JMLR 2026`
   - `state space model neural operator discretization stability 2026`

The decisive PDFs were inspected at definitions and theorems.  General
perspectives, architecture papers and PDE-specific applications were excluded
from object generation.

## Full-text resolution notes

- OpenReview challenge pages occasionally blocked direct PDF URLs.  Stable
  OpenReview snapshot PDFs, proceedings PDFs or arXiv versions from the same
  paper lineage were used.  Publication status was checked separately against
  conference metadata.
- Every source that closes R4-O02--O06 has a full-text theorem/definition locus.
- Sources marked `metadata/abstract only` in `SOURCE_LEDGER.md` are contextual,
  not decisive.
- No kernel was run, no enumeration code was written and no mathematical
  search result was treated as a certificate.

## Phase 1R4B exact-object update — 2026-08-09

This update occurred only after the R4-O01 kernel protocol and constraints were
frozen and hashed in D-0040.  It is not a post-signal S1 audit.

### Frozen-target queries

1. `"second-moment" mantissa Adam convergence lower bound optimizer state quantization`
2. `persistent second moment Adam quantization stationarity`
3. `AdamW optimizer state rounding long-horizon stationarity lower bound`
4. `finite precision Adam convergence rounding optimizer states`
5. `mantissa second moment Adam optimizer`
6. `Adam quantization stationarity optimizer state`

### Full-text loci revisited

- Tang--Li--Zou, arXiv:2510.21314v2 / ICLR 2026: Assumption 3.1,
  Algorithms 1--2, Theorem 4.5 and the horizon-dependent specialization.
- Gupta et al., arXiv:2509.23106: Definition 1 and Theorem 1.
- Benedek--Koren--Fried, arXiv:2606.13894v2: Theorems 4.1--4.2 and Algorithm 1,
  as the closest post-intake state-compression result.

### Result

No returned primary result matched all frozen fields.  Tang gives an upper
bound under all-component relative errors and horizon-dependent parameters;
Gupta gives a one-step lower bound under 8-bit linear quantization of both
moments; Gefen shares the second moment and quantizes the first.  The non-hit is
recorded only as `QUALIFIED`; it is not evidence for truth or priority.
