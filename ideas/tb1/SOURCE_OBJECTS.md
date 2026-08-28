# TB-1 Simultaneously Frozen Source Objects

**Simultaneous freeze time:** `2026-08-10T22:12:18.2694875+08:00`  
**Common status:** `FROZEN SOURCE OBJECT — NOT THEOREM / NOT IDEA / NOT NOVELTY CREDIT`  
**Extension label:** `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED`  
**Normalized source-extraction SHA-256:**
`648B141D8A5B07E6131ACF41E68FD1EAF7022BC8C37FDAB588F0440C29C91DC2`

These three complete cards were frozen together before fatal-gate screening.
They may not be replaced, repaired, split, merged, or transferred after a gate
failure. Scientific fields are numbered exactly `1`--`12`; bibliographic and
acquisition identity is administrative.

---

## TB1-S01 — Critical generalized smoothness for Adam

**Administrative bibliographic identity**

- **Title:** *Convergence of Adam Under Relaxed Assumptions*.
- **Ordered authors:** Haochuan Li; Alexander Rakhlin; Ali Jadbabaie.
- **Venue/year:** Advances in Neural Information Processing Systems 36
  (NeurIPS 2023), Main Conference Track, pp. 52166--52196.
- **DOI / official URL:** `10.52202/075280-2272`;
  <https://proceedings.neurips.cc/paper_files/paper/2023/hash/a3cc50126338b175e56bb3cad134db0b-Abstract-Conference.html>.
- **Version/date:** official NeurIPS 2023 final proceedings PDF; accessed
  `2026-08-10`.
- **Theorem location:** Assumption 2 and Theorem 4.1, Section 4 of the official
  PDF.
- **Acquisition:** optimization discovery stratum `B01`--`B03`; promoted as
  retained lead 4 and theorem extraction `E01`. The search interface did not
  preserve a trustworthy raw engine rank, so no rank is invented.
- **Source text hash:** normalized extraction-file SHA shown above; extraction
  identity `E01`.
- **Object byte hash:** recorded after this simultaneous freeze in
  `SOURCE_OBJECT_MANIFEST.md`.

1. **Source-supported ML phenomenon/claim.** Adam reaches an
   `epsilon`-stationary point with `O(epsilon^{-4})` stochastic-gradient
   complexity without assuming globally bounded gradients, because the source
   proves that gradients stay bounded along the realized trajectory under
   sub-quadratic generalized smoothness.

2. **Exact paper theorem identity.** Li--Rakhlin--Jadbabaie, Assumption 2 plus
   Theorem 4.1, official NeurIPS 2023 final version. The assumption defines the
   growth class; the theorem is the paper's baseline Adam convergence result.

3. **Original theorem fields.** The setting is unconstrained nonconvex
   stochastic optimization of a closed, lower-bounded differentiable objective
   through stochastic gradients. Adam is used with the paper's explicit
   parameter restrictions; centered gradient noise is almost surely bounded.
   The objective is `(rho,L_0,L_rho)`-smooth:
   `||nabla^2 f(x)|| <= L_0 + L_rho ||nabla f(x)||^rho`, `0 <= rho < 2`.
   With probability at least `1-delta`, the theorem controls the trajectory
   gradients and makes the average squared gradient at most `epsilon^2` within
   the stated horizon, yielding `O(epsilon^{-4})` complexity. Native access is
   stochastic first-order information; no Hessian or optimum oracle is given.

4. **ML-community consequence.** The theorem puts a widely used adaptive
   optimizer in a non-globally-smooth regime intended to better reflect neural
   training losses, while retaining a finite stationarity guarantee.

5. **Unique assumption boundary.** Hold Adam, the stochastic-gradient access,
   bounded centered noise, lower boundedness, and the stationarity conclusion
   fixed; change only the exponent condition from `rho < 2` to the critical
   `rho = 2`. This is the sole frozen boundary. Removing noise assumptions or
   changing the optimizer would be theorem drift.

6. **Finite decision-changing representative obligation.**
   `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` decide the critical-growth
   trajectory dichotomy: either derive a finite explicit Lyapunov/stop-time
   inequality that prevents gradient escape for source-form Adam at `rho=2`,
   or exhibit and certify one closed, lower-bounded, twice-differentiable
   one-dimensional `(2,L_0,L_2)`-smooth objective and admissible deterministic
   Adam orbit that violates the source stationarity conclusion. The positive
   inequality would close the only exponent slack in the source mechanism; the
   negative scalar instance would be a member of the native theorem class and
   therefore falsify its uniform critical-exponent extension. No such
   inequality or instance is executed here.

7. **One primary proof route.**
   `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` adapt the source's stopped
   trajectory contradiction so that the Adam denominator self-normalizes the
   quadratic local-smoothness growth at `rho=2`, producing a critical
   energy-descent inequality without an a priori gradient bound.

8. **One hostile falsifier.** Seek a same-interface univariate, closed,
   lower-bounded `rho=2` objective whose curvature/gradient growth drives the
   momentum-normalization recursion into an oscillating, nonstationary or
   gradient-escaping orbit under parameters allowed by the source theorem.
   This is a falsifier specification, not a constructed counterexample.

9. **Closest-theorem collision targets.** The source itself; the concurrent
   NeurIPS 2023 *Convex and Non-convex Optimization Under Generalized
   Smoothness* (critical `rho=2` lower-bound behavior for GD/SGD, not frozen
   Adam); classical Adam divergence examples with different smoothness or
   parameter interfaces; and later generalized-smoothness Adam analyses.
   Comparison fields are optimizer, same objective class, noise model,
   exponent, parameter regime, and stationarity conclusion. Search non-hit is
   not novelty evidence.

10. **Failure-to-paper-floor fallback and minimal natural repair.**
    `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` if the uniform `rho=2`
    extension is false, a sharp Adam-specific `rho<2`/`rho=2` boundary with a
    certified native counterexample could reach the negative floor. The weakest
    admissible repair would be a trajectory-checkable logarithmic/initial-gap
    restriction that directly rules out the identified escape mechanism; a
    global bounded-gradient assumption is not a natural repair.

11. **Anticipated independent nonstandard breakthroughs.** Count `1`, with
    medium confidence: a critical-exponent Adam trajectory classification.
    Once supplied, the source's concentration and descent bookkeeping appear
    reusable. Risk: the positive inequality and negative construction may
    separate into two unrelated obligations, which would increase the count
    and fail a later gate.

12. **Resource and oracle requirements.** The central obligation is analytic;
    a future approved falsifier audit could be symbolic/rational and CPU-scale.
    It needs no GPU, data set, Hessian, hidden optimum, or experiment. TB-1
    authorizes zero proof, probe, counterexample construction, symbolic
    calculation, solver, or experiment.

---

## TB1-S02 — Dependence boundary in mixture-based in-context learning

**Administrative bibliographic identity**

- **Title:** *The Learnability of In-Context Learning*.
- **Ordered authors:** Noam Wies; Yoav Levine; Amnon Shashua.
- **Venue/year:** Advances in Neural Information Processing Systems 36
  (NeurIPS 2023), Main Conference Track, pp. 36637--36651.
- **DOI / official URL:** `10.52202/075280-1593`;
  <https://proceedings.neurips.cc/paper_files/paper/2023/hash/73950f0eb4ac0925dc71ba2406893320-Abstract-Conference.html>.
- **Version/date:** official NeurIPS 2023 final proceedings PDF; accessed
  `2026-08-10`.
- **Theorem location:** Assumption 2 on PDF p. 5; Theorem 2 on PDF p. 7;
  Section 4; Lemma 1 proof in Appendix A.
- **Acquisition:** `B04`, exact frozen in-context-learning restrictive-
  assumption query; retained lead 6, theorem extraction `E02`. Raw engine rank
  was not persistently exposed and is not reconstructed.
- **Source text hash:** normalized extraction-file SHA shown above; extraction
  identity `E02`.
- **Object byte hash:** recorded after this simultaneous freeze in
  `SOURCE_OBJECT_MANIFEST.md`.

1. **Source-supported ML phenomenon/claim.** In the paper's PAC framework, a
   fixed pretrained predictor can efficiently perform downstream in-context
   learning when the pretraining distribution is a mixture of latent tasks;
   the proof identifies the task by concentration of prompt likelihood ratios.

2. **Exact paper theorem identity.** Wies--Levine--Shashua, Assumption 2 and
   Theorem 2, official NeurIPS 2023 final version. Theorem 2 is the main
   efficient in-context learnability statement; Lemma 1 supplies task-mixture
   likelihood dominance.

3. **Original theorem fields.** A pretraining distribution is a mixture over
   concept/string distributions. An Assumption-1 pretraining algorithm learns
   a predictor approximating the mixture; its weights are frozen. A prompt is
   made by concatenating `k` i.i.d. downstream labeled examples, followed by a
   test input. Assumptions 2--4 impose approximate concatenation independence,
   delimiter/label probability controls, and finite string length/probability
   ratios. With the theorem's task margin and inter-component KL separation,
   the downstream class is efficiently in-context learnable in the stated PAC
   sense. Native access is pretraining samples and prompt strings, not concept
   labels or the latent component at test time.

4. **ML-community consequence.** The source gives a finite-sample formalization
   of ICL as latent-task identification by a frozen predictor, linking prompt
   length and pretraining quality to downstream prediction.

5. **Unique assumption boundary.** Change only Assumption 2's uniform
   approximate independence of concatenated strings to a declared dependent
   within-concept prompt law; keep the mixture/pretraining interface,
   delimiter controls, task margin/KL conditions, and PAC conclusion fixed.
   This does not authorize arbitrary changes to the transformer architecture,
   access to latent task labels, or a new learner.

6. **Finite decision-changing representative obligation.**
   `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` decide whether the source's
   component likelihood-ratio dominance extends from i.i.d. prompt increments
   to a fixed explicitly parameterized finite-state Markov/mixing family at an
   effective information rate, or whether a two-component binary finite-state
   family satisfying the other frozen source conditions can keep posterior
   component error bounded away from zero. The positive lemma would replace
   the only independence use in Lemma 1; the negative family would lie inside
   the proposed dependence extension and block a uniform theorem. It does not
   purport to represent every dependent process.

7. **One primary proof route.**
   `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` rewrite the prompt
   log-likelihood ratio as a Markov additive functional and use a
   mixing/martingale concentration inequality whose rate is the conditional
   information rate, then substitute it into the source's posterior-dominance
   and margin argument.

8. **One hostile falsifier.** Specify two same-interface concepts with the
   source's marginal label margin and KL separation but dependent prompt
   transitions that cancel or repeatedly reset the accumulated log-likelihood,
   preventing posterior concentration and ICL risk decay. This is a route only;
   no family is constructed in TB-1.

9. **Closest-theorem collision targets.** The source itself; later theory of
   noisy/dependent ICL; linear/low-dimensional transformer ICL theory; latent
   concept and Bayesian sequence-prediction results; and concentration for
   hidden/Markov additive likelihood ratios. Comparison fields are the frozen
   pretrained predictor, mixture/string model, task-label access, dependence
   assumption, margin/KL conditions, PAC conclusion, and efficiency. Search
   non-hit carries no novelty credit.

10. **Failure-to-paper-floor fallback and minimal natural repair.**
    `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` if arbitrary dependence
    destroys learnability, a matching dependence-rate boundary—positive above
    an effective-information/mixing threshold and negative at zero rate—could
    meet the floor. The minimal repair is an explicit within-concept mixing or
    conditional-information lower bound; latent task labels or an oracle
    posterior are forbidden repairs.

11. **Anticipated independent nonstandard breakthroughs.** Count `1`, with
    low-to-medium confidence: a dependence-sensitive posterior-dominance
    theorem that also supplies a native negative boundary. The rest of the PAC
    conversion is source-backed. Risk: connecting the finite-state obligation
    to the full string model may require a second representation theorem.

12. **Resource and oracle requirements.** The central work is probability and
    learning theory. A future approved audit could use exact finite-state
    symbolic/CPU checks, but the theorem cannot depend on them. No GPU, learned
    latent labels, posterior oracle, or large-model experiment is required.
    TB-1 executes none of this work.

---

## TB1-S03 — Initialization boundary for exact mean-field Gauss--Newton

**Administrative bibliographic identity**

- **Title:** *Rethinking Gauss-Newton for learning over-parameterized models*.
- **Ordered authors:** Michael Arbel; Romain Menegaux; Pierre Wolinski.
- **Venue/year:** Advances in Neural Information Processing Systems 36
  (NeurIPS 2023), Main Conference Track, pp. 33379--33402.
- **DOI / official URL:** `10.52202/075280-1451`;
  <https://proceedings.neurips.cc/paper_files/paper/2023/hash/6a14c7f9fb3f42645cfa6bd5aa446819-Abstract-Conference.html>.
- **Version/date:** official NeurIPS 2023 final proceedings PDF; accessed
  `2026-08-10`.
- **Theorem location:** Proposition 3, Section 4.2, PDF p. 6 (printed p. 5),
  proof in Appendix B.4.
- **Acquisition:** `B01`, optimization restrictive-assumption query family;
  retained lead 1, theorem extraction `E03`. Raw engine rank was not
  persistently exposed and is not reconstructed.
- **Source text hash:** normalized extraction-file SHA shown above; extraction
  identity `E03`.
- **Object byte hash:** recorded after this simultaneous freeze in
  `SOURCE_OBJECT_MANIFEST.md`.

1. **Source-supported ML phenomenon/claim.** Exact continuous-time
   Gauss--Newton globally converges at a linear rate for over-parameterized
   one-hidden-layer regression in the mean-field regime when the hidden
   features are diverse and the initial linear layer is already nearly
   optimal.

2. **Exact paper theorem identity.** Arbel--Menegaux--Wolinski, Proposition 3,
   official NeurIPS 2023 final version. It upgrades the source's conditional
   no-blow-up convergence result (Proposition 1) by an explicit initialization
   certificate.

3. **Original theorem fields.** The source studies noiseless supervised
   regression on nondegenerate samples with finite- or infinite-width
   one-hidden-layer networks, a nonnegative smooth strongly convex loss in
   prediction space, exact deterministic generalized Gauss--Newton flow, an
   invertible initial hidden-feature Gram (Assumption A), bounded positive and
   differentiable metric `H_w` (Assumption B), twice continuously
   differentiable activation, and the equation-(7) initial gradient threshold.
   Under those conditions the flow exists for all time, converges linearly to
   zero training objective, and remains in the radius-`R` parameter ball.
   Native access is the model, data, loss derivatives, and exact GN flow; the
   result is continuous-time and supplies no polynomial discrete algorithm.

4. **ML-community consequence.** The result identifies a global feature-
   learning-regime convergence certificate for exact GN without relying on the
   fixed-kernel NTK limit, but the linear-layer fine-tuning requirement limits
   what it says about ordinary initialization.

5. **Unique assumption boundary.** Remove only the equation-(7) near-optimal
   initial linear-layer condition; retain exact continuous-time GN, the
   mean-field one-hidden-layer regression setting, Assumptions A/B, smooth
   activation/loss, and the same global convergence conclusion. Discrete or
   stochastic GN is outside this object.

6. **Finite decision-changing representative obligation.**
   `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` decide whether a coupled
   loss/smallest-NTK-eigenvalue differential inequality prevents singularity
   from ordinary non-fine-tuned initial linear weights in a source-native
   finite-data mean-field microcosm, or whether an exact smooth member reaches
   NTK singularity/finite-time blow-up. A representativeness gap remains: a
   positive result in one microcosm would not by itself control the full
   mean-field theorem class.

7. **One primary proof route.**
   `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` couple the source's
   prediction-loss decay with a differential inequality for the smallest NTK
   eigenvalue so that eigenvalue recovery, rather than small total motion from
   a nearly optimized linear layer, rules out finite-time singularity.

8. **One hostile falsifier.** Seek an exact smooth one-hidden-layer,
   nondegenerate-data instance with ordinary linear initialization satisfying
   Assumptions A/B whose GN flow makes its NTK singular in finite time. This is
   a specification, not a construction.

9. **Closest-theorem collision targets.** Source Propositions 1 and 3 and
   Appendix B.3; global GN results in fixed-NTK, regularized, linear-network,
   and nondegenerate-Jacobian regimes; gradient-flow mean-field convergence
   from small initial loss. Comparison fields are exact versus regularized GN,
   continuous versus discrete time, mean-field versus NTK, initialization,
   Gram/NTK control, and conclusion. Non-hit gives no novelty credit.

10. **Failure-to-paper-floor fallback and minimal natural repair.**
    `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED:` if global convergence from
    ordinary initialization is false, a sharp basin threshold relating initial
    residual and kernel degeneracy plus a native blow-up family could be a
    boundary result. The minimal repair is the weakest observable initial
    residual/eigenvalue relation that excludes the failure, not another hidden
    fine-tuning oracle.

11. **Anticipated independent nonstandard breakthroughs.** Count `2`, with
    high risk: global positive NTK recovery/control from nonlocal motion, and a
    representative negative singularity mechanism. They are not presently a
    shared finite certificate; this fact is frozen rather than concealed.

12. **Resource and oracle requirements.** The object is analytic and exact;
    a future approved low-dimensional sanity audit could be symbolic/CPU-scale.
    The source's exact GN uses model Jacobian/linear solves but no learned
    optimum oracle after initialization. TB-1 authorizes no proof, flow
    integration, symbolic construction, solver, GPU experiment, or data study.

## Simultaneous-freeze integrity

- Frozen object count: `3` (cap reached, not a survival quota).
- Pairwise pre-deduplication basis: Adam generalized-smoothness exponent;
  latent-mixture prompt dependence; and GN initialization/kernel singularity
  have different ML problems, native inputs, mathematical mechanisms, and
  negative certificates.
- Fatal-screen observation state: `NOT YET OBSERVED OR WRITTEN` at freeze.
- Amendment status: none. Subsequent files may record outcomes but cannot alter
  these cards.
