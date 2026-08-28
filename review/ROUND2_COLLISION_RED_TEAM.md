> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Phase 1R2.5 Adversarial Paper-Floor Audit

## R2-G01 — MoE causal-proxy boundary

1. **Strongest possible one-sentence story:** characterize when router-derived
   expert scores predict coalition-aware functional loss under intervention.
2. **Reject-level objection:** the alleged boundary variable is either measured
   by the same ablations it predicts or fails to identify expert functions;
   released-model experiments, not a theorem, carry the claim.
3. **Most dangerous collision:** Salomone, Gandhi and Asaria's preregistered
   causal modularity protocol, together with Engmann/Yoon's conditional
   proxy-to-ablation regimes.
4. **Most dangerous standard reduction:** two MoEs can share routing summaries
   while their expert functions are arbitrarily replaced; absent a structural
   router/function assumption, proxy statistics do not identify intervention
   effects.
5. **Minimum full-paper result:** an observable pre-intervention coefficient;
   necessity and sufficiency or matching positive/negative regimes; coalition
   interventions; finite-sample estimation; several model families; and
   released-model validation.
6. **Object after removing attractive wording:** prediction of ablation damage
   from a nonidentifying routing statistic.
7. **Evidence without GPUs:** toy constructions can show impossibility, but they
   cannot support the claimed practical boundary; credible positive evidence
   requires large released MoEs.
8. **Why an Area Chair still rejects:** the mathematics is a generic
   identifiability warning and the contribution is judged as an underpowered
   empirical interpretability audit.

**Disposition forced by this audit:** `DEMOTE-NOT-THEORY`.

## R2-G02 — minimal history for deletion

1. **Strongest possible one-sentence story:** identify the least retained
   training information that permits retrain-consistent deletion for
   path-dependent learners.
2. **Reject-level objection:** the universal minimum is the deletion-answer
   equivalence class; after specifying storage/access, COLT 2023/2025 and exact
   replay/checkpoint work already occupy the concrete problem.
3. **Most dangerous collision:** Cherapanamjeri et al., *The Space Complexity of
   Learning-Unlearning Algorithms* (COLT 2025), backed by Ghazi et al.'s ticketed
   schemes.
4. **Most dangerous standard reduction:** histories are equivalent exactly when
   every allowed deletion query has the same answer; exact affine chains further
   reduce to dynamic noncommutative word products.
5. **Minimum full-paper result:** a declared bit and deletion-time model; a
   natural multistage learner class beyond quadratics; a strict intermediate
   representation with explicit decoder; matching lower bound; stable
   approximate extension; and a consequence not inherited from generic dynamic
   computation.
6. **Object after removing attractive wording:** sufficient statistics for a
   family of counterfactual program outputs.
7. **Evidence without GPUs:** yes for information bounds, but the unrestricted
   theorem is tautological and a natural restricted class has not survived the
   mapping identity.
8. **Why an Area Chair still rejects:** the central object is underdefined, the
   trace list is not ordered, and the concrete content is a reformulation of
   memory, replay or incremental-computation results.

**Disposition forced by this audit:** `CLOSED/KILL`.

## R2-G03 — exposure weighting and noncommuting curvature

1. **Strongest possible one-sentence story:** characterize when two curricula
   with matched component exposure have different finite-step risk because their
   affine gradient maps do not commute.
2. **Reject-level objection:** this is `AB != BA` plus the affine bias block;
   BCH/ordered-product expansions and reshuffling theory already provide the
   mechanism and finite-epoch consequences.
3. **Most dangerous collision:** Lok, Sonthalia and Rebrova's exact
   noncommutative error dynamics, with Liu's finite-epoch reshuffling result.
4. **Most dangerous standard reduction:** homogeneous-coordinate lifting turns
   every affine update into a matrix; order sensitivity is precisely the
   commutator/ordered-product difference.
5. **Minimum full-paper result:** an ex ante observable quality statistic that
   controls the sign and scale of finite-time terminal-risk order effects;
   matching lower/upper characterization; extension beyond quadratics; and a
   learning implication not already supplied by reshuffling theory.
6. **Object after removing attractive wording:** comparison of products of
   noncommuting affine maps.
7. **Evidence without GPUs:** exact algebra is possible, but it establishes the
   collision rather than a paper-scale residual.
8. **Why an Area Chair still rejects:** the mathematical identity is standard,
   the quality variable is ungrounded, and the remaining result is a short
   optimization note without a distinct ML message.

**Disposition forced by this audit:** `CLOSED/KILL`.

## Cross-record rejection synthesis

G01 needs empirical model access to substantiate the phenomenon.  G02 needs a
new access/computation model to become non-tautological, at which point strong
prior theories apply.  G03 is exactly analyzable but the analysis exposes a
standard ordered-product mechanism.  None retains a complete-paper identity
after the strongest narrative language is removed.
