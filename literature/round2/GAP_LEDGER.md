# Round 2 Gap Ledger

These are **mapping admissions only**.  They are not Ideas, candidate main
theorems, proof programs or selected directions.

## R2-G01

- **Gap ID:** `R2-G01`
- **Frontier:** mixture-of-experts routing, balance and specialization.
- **ML phenomenon:** common routing summaries fail to predict causal ablation
  effects in high-redundancy MoEs, while load-balancing scope changes measured
  specialization and counterfactual routes reveal token-conditional failures.
- **Precise unresolved gap:** whether observational routing proxies become
  causally informative across a sharp, reproducible boundary controlled by
  redundancy (`k/E` and substitutability) and balancing scope.
- **Why ICLR cares:** it determines when routing-based pruning and
  interpretability claims are evidentially licensed.
- **Current best explanation/results:** balance can homogenize experts;
  geometry can drive routes; high redundancy makes selection criteria
  interchangeable; counterfactual route quality differs on fragile tokens.
- **Existing theory cannot distinguish:** structural proxy failure caused by
  redundant committees versus failure caused by the router's counterfactual blind spot.
- **Evidence type:** `VERIFIED RESULT` for neighboring phenomena; `OUR
  INFERENCE` for the proposed boundary.
- **Observable primitive:** routing weights/frequencies, activations, geometry
  and held-out ablation `delta loss`.
- **Native computational interface:** forward and expert-ablation evaluation of
  an explicitly encoded finite MoE.
- **Information model:** observational proxy input, interventional evaluation label.
- **First decisive obligation:** matched small-MoE phase map over `E`, `k/E`,
  balance scope and cluster separation; require a replicated high-redundancy
  null and low-redundancy positive regime.
- **Cheapest falsification:** no sign-stable positive cell at low redundancy.
- **Strongest plausible contribution:** necessary/sufficient or phase-boundary
  characterization for proxy-to-ablation validity.
- **Credible paper floor:** negative redundant-regime mechanism plus a positive
  nonredundant regime and one released-model confirmation.
- **Value if conjecture false:** a broad counterexample showing these proxies
  remain invalid even without committee redundancy, provided it exceeds the
  existing three-model audit; toy null alone is below floor.
- **Closest 5--8 works:** Fedus et al. 2022; Qiu et al. 2025; Guo et al. 2025;
  Wang et al. 2026; Engmann et al. 2026; Yoon et al. 2026; Ternovtsii and Bilak 2026.
- **Cross-community collision risk:** **high**—causal interpretability, pruning
  and counterfactual routing already touch the target.
- **Assumption realism:** medium; ablation is native, but small-MoE redundancy
  may not represent production models.
- **Single- or double-breakthrough classification:** single breakthrough,
  conditional on no direct boundary theorem.
- **Compute:** CPU toy; released-model confirmation may require bounded GPU inference.
- **Strongest Reviewer 2 attack:** “This is a grid of correlations around an
  already published causal audit, not theory.”
- **Immediate kill:** a prior theorem/experiment already maps proxy validity
  against redundancy and balancing scope, or the positive cell is not robust.
- **Confidence:** medium-low (`0.43` that a distinct formulation survives the
  next collision audit; not a success probability for a paper).
- **Outstanding search:** pruning-identifiability theory, conditional
  computation redundancy metrics, and final 2026 MoE proceedings.

## R2-G02

- **Gap ID:** `R2-G02`
- **Frontier:** multistage machine unlearning.
- **ML phenomenon:** deletion outcomes depend on training-stage order, so final
  parameters plus local forget gradients do not determine retrain-consistent behavior.
- **Precise unresolved gap:** characterize the minimal stored training-history
  information required to identify delete-then-retrain output for a declared
  finite multistage learner, and separate named trace interfaces.
- **Why ICLR cares:** it converts an ill-posed deletion promise into an explicit
  information/storage boundary for modern post-training pipelines.
- **Current best explanation/results:** path-oblivious/local unlearning is
  impossible in broad multistage examples; checkpoint and influence-style
  methods store different amounts of history.
- **Existing theory cannot distinguish:** which trace classes are strictly more
  informative and whether any compressed trace is sufficient without rollback.
- **Evidence type:** `VERIFIED RESULT` for path dependence; `OUR INFERENCE` for
  the minimal-statistic gap; `SEARCH NON-RESULT` is not novelty evidence.
- **Observable primitive:** final state plus an explicitly declared trace map.
- **Native computational interface:** finite training update maps; retraining is
  evaluation-only.
- **Information model:** histories are equivalent iff they produce the same
  allowed trace and final state.
- **First decisive obligation:** exact rational 2D multistage histories that
  separate final-only, checkpoint, cumulative-update and low-rank sketch interfaces.
- **Cheapest falsification:** every sufficient trace is rollback-equivalent, or
  the claimed separation is already Yu et al.'s path-oblivious example.
- **Strongest plausible contribution:** a tight hierarchy or minimal sufficient
  statistic for a declared class, with storage/deletion-time accounting.
- **Credible paper floor:** strict lower-bound hierarchy beyond final-only
  impossibility; positive neural algorithm is not required for the first floor.
- **Value if conjecture false:** a proof that broad sketch classes remain
  insufficient, but only if it strictly strengthens existing path dependence.
- **Closest works:** Bourtoule et al. 2021 (SISA); Chourasia and Shah 2023;
  Gupta et al. 2024; Block et al. 2025; Yu et al. 2025; stored-influence/history
  methods catalogued by Xu et al. 2025.
- **Cross-community collision risk:** **high**—unlearning systems already store
  checkpoints/gradients and streaming lower bounds may subsume the hierarchy.
- **Assumption realism:** medium-low until randomized training and a nonlinear
  class are addressed.
- **Single- or double-breakthrough classification:** single breakthrough only
  under the negative/information-
  hierarchy scope; otherwise double and killed.
- **Compute:** exact rational CPU algebra.
- **Strongest Reviewer 2 attack:** “Minimal history for quadratics is a storage
  exercise; useful sufficiency for neural pipelines needs the second
  representation breakthrough the protocol forbids.”
- **Immediate kill:** direct trace-hierarchy prior work, or no strict
  intermediate information class between path obliviousness and rollback.
- **Confidence:** low-medium (`0.35`).
- **Outstanding search:** streaming/checkpoint lower bounds, reproducible
  training, deletion compliance and randomized-composition theory.

## R2-G03

- **Gap ID:** `R2-G03`
- **Frontier:** data curriculum, learning-rate scheduling and finite-sum optimization.
- **ML phenomenon:** ascending quality order helps LLM pretraining with constant
  LR but loses much of its advantage under aggressive LR decay.
- **Precise unresolved gap:** determine when the interaction is fully explained
  by scalar step-size/exposure weighting and when noncommuting sample/domain
  curvature creates an irreducible order effect.
- **Why ICLR cares:** it tests the mechanism behind an ICLR 2026 design claim
  and can delimit when curriculum and optimizer schedules must be co-designed.
- **Current best explanation/results:** Luo et al. show LR as an implicit
  importance weight and prove a 2D identity-Hessian construction; shuffling-SGD
  theory studies noncommutative products but not this quality/LR explanation.
- **Existing theory cannot distinguish:** matched exposure with commuting versus
  noncommuting Hessians under quality-ordered schedules.
- **Evidence type:** `VERIFIED RESULT` for the empirical interaction and adjacent
  noncommutative dynamics; `OUR INFERENCE` for the boundary.
- **Observable primitive:** finite quadratic loss matrices/vectors, schedule,
  LR sequence and exact iterates.
- **Native computational interface:** ordinary explicitly encoded one-pass SGD.
- **Information model:** full finite problem data; no oracle.
- **First decisive obligation:** rational `2 x 2` commuting/noncommuting
  quadratic pair with matched per-domain cumulative step exposure; test the
  affine-update commutator characterization.
- **Cheapest falsification:** exact expansion reduces the apparent mechanism to
  existing scalar weighting, or a small counterexample destroys the proposed iff.
- **Strongest plausible contribution:** sharp necessary/sufficient boundary,
  or a minimal counterexample and replacement invariant explaining when the
  ICLR 2026 mechanism transfers beyond identity Hessians.
- **Credible paper floor:** two-sided operator characterization linked to the
  verified phenomenon, with a CPU-scale nonlinear sanity check; a bare quadratic
  calculation is below floor.
- **Value if conjecture false:** a counterexample to commutator-only explanation
  can be valuable if it identifies the correct affine invariant.
- **Closest works:** Weinshall and Amir 2020; Haochen and Sra 2019; Safran and
  Shamir 2020; Cha et al. 2023; Lok et al. 2025; Liu 2026; Luo et al. 2026.
- **Cross-community collision risk:** **very high**—random reshuffling already
  analyzes ordered noncommutative matrix products.
- **Assumption realism:** medium; the finite losses are native, but “quality”
  must not be reverse-engineered from the desired order.
- **Single- or double-breakthrough classification:** single breakthrough if the
  exact delta from shuffling SGD survives.
- **Compute:** symbolic/rational CPU only for first obligation.
- **Strongest Reviewer 2 attack:** “This is known finite-sum reshuffling theory
  relabeled as curriculum learning; Luo et al. already supplied the ML story.”
- **Immediate kill:** field-level equivalence to Lok/Liu/random-reshuffling
  results, or no invariant beyond scalar exposure and standard matrix products.
- **Confidence:** medium (`0.48`).
- **Outstanding search:** formulation-level theorem comparison with
  noncommutative AM--GM, single-shuffle, incremental-gradient and curriculum pacing theory.

## Admission count

Three records survive.  The target range of five to eight was not used as a
quota, and no rejected front generated a replacement.

## Phase 1R2.5 terminal supersession

The preceding admission count records the output of Phase 1R2 only.  After the
frozen formulation-level collision audit, it no longer represents active project
status.

| Gap | Phase 1R2.5 disposition | Decisive gate | Reuse rule |
|---|---|---|---|
| `R2-G01` | `DEMOTE-NOT-THEORY` | no observable, noncircular theorem variable; credible validation is a large-model intervention audit | retain ID only as an empirical-direction archive; no Idea Generation |
| `R2-G02` | `CLOSED/KILL` | universal minimum is tautological; named traces are not a strict hierarchy; concrete access models collide | any restricted learner/cost model requires a new mapping ID |
| `R2-G03` | `CLOSED/KILL` | exact affine product is standard commutator/ordered-product algebra already embedded in reshuffling theory | any different quality mechanism requires a new mapping ID |

**Active Round 2 survivors:** zero.  No Round 2 gap is authorized for Idea
Generation, and no killed/demoted record generated a replacement.
