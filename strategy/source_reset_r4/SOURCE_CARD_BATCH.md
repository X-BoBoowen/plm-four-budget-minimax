# SOURCE-RESET-R4 Frozen Source Card Batch

**Batch status:** `SIMULTANEOUSLY FROZEN — PRE-GATE`  
**Freeze time:** `2026-08-11T17:35:53.9740569+08:00`  
**Cards:** 3  
**Replacement/refill/theorem drift:** 0  
**Epistemic status of every candidate theorem:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`

No Card-level gate judgment was made before the three immutable Cards below were frozen.

## R4-C01 — Relative mode-mass stability from localized diffusion score error

1. **ID:** `R4-C01`.
2. **Source theorem/phenomenon:** FT03 Theorem 2 gives global L2-score-error to TV stability; FT04 controls low-density regions and early stopping; FT05 reduces multi-modal sampling to conditionally log-concave stages and exposes conditional covariance as a crude bottleneck.
3. **Exact ML problem:** global TV tolerance permits a mode of mass below that tolerance to disappear; identify a native error condition yielding *relative* preservation of every nonnegligible mode.
4. **Source-native setting:** OU score-based diffusion for a `K`-component spherical Gaussian mixture `p0 = sum_a w_a N(mu_a,sigma^2 I_d)` with `w_a >= w_min`, separated means, a discretized reverse SDE, and the same per-time score-access model as FT03.
5. **Access model:** samples from `p0` for training and an approximate score `s_hat_t`; analysis may refer to the true score exactly as FT03's score-error assumption does. No component labels are given to the learner.
6. **Quantified parameters:** `d,K,w_min,sigma,Delta,T,t0,h,L,epsilon_loc,tau` with `Delta=min_{a!=b}||mu_a-mu_b||` and explicit separation `Delta/sigma >= 8 sqrt(log(K/w_min))`.
7. **Source conclusion:** global integrated L2 score error plus discretization controls global TV; conditional-covariance bounds yield a robust multi-stage reduction.
8. **Exact unresolved residual:** neither source yields relative component-mass error below the global TV scale using a mode-local error budget.
9. **Proposed central lemma:** define time-varying score-basin cells `C_a(t)` by the `K` stable basins of the true smoothed-density score flow and `E_a = int_{t0}^T int_{C_a(t)} ||s_hat_t-s_t||^2 p_t dx dt`. Then reverse-flow probability flux across each moving cell boundary is bounded by `c[sqrt(E_a)+w_a exp(-Delta^2/(32 sigma^2))]`, without summing error from other cells.
10. **Full candidate theorem signature:** for every admissible mixture and score estimate satisfying `E_a <= epsilon_loc^2 w_a^2` for all `a`, and `h <= c/(L^2 d)`, the sampler output `p_hat_0` satisfies `max_a |p_hat_0(C_a(0))-w_a|/w_a <= C[epsilon_loc + exp(-Delta^2/(32 sigma^2))/w_min + L sqrt(d h T)]` with probability at least `1-tau` after adding the source-backed statistical score-estimation term. This statement is unproved.
11. **Why central:** it is the only proposed step that prevents error in high-mass regions from paying for disappearance of a rare mode.
12. **One-sentence paper story:** Existing score-error theory controls global distribution distance, but relative mode retention would be controlled by localized reverse-flow flux because global averaging can hide a rare-mode failure.
13. **Source-backed downstream implication:** combine the lemma with FT03 discretization/Girsanov control and FT04 score estimation to obtain mode-relative sample guarantees for separated mixtures.
14. **Natural witness:** separated imbalanced Gaussian mixtures, a standard analytic proxy for mode dropping.
15. **CPU validation possibility:** certified one-dimensional two- and three-Gaussian interval calculations could bound cell flux and mode mass; no execution is authorized.
16. **Closest work:** FT03--FT05, especially FT05 Lemma 1 and conditional-covariance trajectory.
17. **Possible collision vocabulary:** componentwise score error, local Girsanov stability, metastable mass preservation, conductance-weighted diffusion error, mode coverage guarantee.
18. **Positive proof route:** stopped reverse processes on moving score basins; local change of measure up to boundary hitting; boundary-flux bound from mixture separation.
19. **First nonstandard obligation:** a local change-of-measure inequality that does not reintroduce global score error or a hidden component-label oracle.
20. **Complete dependency graph:** mixture geometry -> score-basin regularity [routine mixture calculus] -> **NEW NONSTANDARD local flux lemma** -> FT03 reverse/discretization composition -> FT04 statistical lift.
21. **Cheap falsifier:** one-dimensional two-Gaussian mixtures with rational weights/means/variance, piecewise-defined score perturbations supported near one basin boundary, certified by interval bounds.
22. **Falsifier success certificate:** all Card assumptions hold while local `E_a` obeys the threshold and the relative output mass error exceeds the claimed right-hand side.
23. **Falsifier failure certificate:** an exhaustive analytic reduction proves the extremal perturbation over the bounded one-dimensional family is attained in finitely many sign/endpoint cells and all satisfy the inequality; grid non-hit is not a certificate.
24. **Scalar-to-target geometry bridge:** the stopped-process flux lemma itself; no separate high-dimensional tensorization may be added.
25. **Parameter-boundary behavior:** the guarantee is allowed to become vacuous as `w_min -> 0`, `Delta/sigma` approaches the nonseparation threshold, `t0 -> 0` without smoothness, or `h` grows; at `K=1` it reduces to global stability.
26. **Strongest Reviewer-2 attack:** moving score basins and their local errors use the unknown true density and may merely restate event-wise TV after dividing by `w_min`.
27. **Kill condition:** hidden component information is necessary; the bound follows from global TV plus division by `w_min`; a legal one-dimensional counterexample exists; or local-to-global lift needs a second theorem.
28. **Confidence with evidence basis:** low--medium; three full texts verify importance and the exact global/local gap, but no source verifies the proposed local flux inequality.

## R4-C02 — Entry into proper routing under joint patch-level MoE training

1. **ID:** `R4-C02`.
2. **Source theorem/phenomenon:** FT06 Theorem 4.5 is conditional on Assumption 4.4 and explicitly leaves its joint-router proof open; FT07 proves load-band entry only for a stylized bias system; FT08 gives a population-balancing mirror-descent interpretation without task generalization.
3. **Exact ML problem:** determine whether task-loss joint SGD itself makes at least one expert per class consistently select the discriminative patch, thereby making the published pMoE sample-efficiency theorem end to end.
4. **Source-native setting:** exactly FT06's binary patch distribution, pMoE equation (1), top-`l` routing, ReLU experts, fixed Gaussian output weights, Gaussian router/expert initialization, logistic loss, and joint mini-batch SGD.
5. **Access model:** labeled training samples and gradients already used by the source algorithm; no router oracle, expert labels, or post-hoc assignment.
6. **Quantified parameters:** source `d,n,l,p,k,m,N,B,T,epsilon,delta_d,delta_r,delta,l_star` and failure probability `tau`; `T=N/B` and the source lower bounds in Theorem 4.5 remain unchanged.
7. **Source conclusion:** if eventual proper routing holds, joint pMoE obtains the source polynomial generalization guarantee.
8. **Exact unresolved residual:** source Assumption 4.4 is not proved from joint SGD; existing load-balancing theorems do not imply class-discriminative routing.
9. **Proposed central lemma:** under the source parameter conditions and `l >= l_star`, with probability at least `1-tau` over data, initialization, and mini-batches, there exist experts `s_+,s_-` and `T' <= T/2` such that for every `t in [T',T]` and every source-distribution input of class `y`, the corresponding discriminative patch is in expert `s_y`'s top-`l` set and has maximal gate value among that set.
10. **Full candidate theorem signature:** for every `epsilon,tau in (0,1/4)` and every FT06-admissible distribution, if all Theorem 4.5 size/sample/batch/step conditions hold with each logarithmic confidence factor replaced by `log(poly(n,p,k,m,T)/tau)`, then the central lemma holds and Theorem 4.5's stated `1-epsilon` population accuracy follows without Assumption 4.4. This statement is unproved; no exponent is silently improved.
11. **Why central:** it deletes the sole explicit unproved assumption between the native joint-training algorithm and FT06's end-to-end guarantee.
12. **One-sentence paper story:** Existing pMoE theory predicts a polynomial sample advantage only after assuming proper routing, but the target would show that joint task gradients create that routing because discriminative patches induce a persistent router-gradient drift.
13. **Source-backed downstream implication:** FT06 Theorem 4.5 applies verbatim once the lemma is established.
14. **Natural witness:** the exact localized-discriminative-patch data model used to motivate patch routing in the source paper.
15. **CPU validation possibility:** exact small `k=2,n=2,l=1,d=2` update-region analysis and bounded rational/interval certificates; no run is authorized.
16. **Closest work:** FT06 Assumption 4.4/Theorem 4.5; FT07 balance-band dynamics; FT08 population balancing; current specialization-dynamics work located in S3 search.
17. **Possible collision vocabulary:** joint router convergence, discriminative routing, MoE specialization dynamics, top-k gating SGD, router--expert coupling, expert assignment recovery.
18. **Positive proof route:** condition on a source-good initialization; decompose router gradient into discriminative drift plus expert-weight/noise terms; prove a self-reinforcing margin potential enters and remains in a routing cone.
19. **First nonstandard obligation:** a coupled router--expert drift lemma uniform over future SGD iterates.
20. **Complete dependency graph:** source initialization/concentration [source-backed] -> **NEW NONSTANDARD coupled routing-cone entry/invariance theorem** -> Assumption 4.4 -> FT06 Theorem 4.5.
21. **Cheap falsifier:** the minimal two-class/two-patch/two-expert system, partitioned by ReLU and top-1 routing regions, with symmetric and weakly asymmetric source-admissible initializations.
22. **Falsifier success certificate:** a positive-measure admissible initialization cell and mini-batch sequence has a certified invariant/cycle or wrong-specialization region lasting through `T`, violating the probability statement.
23. **Falsifier failure certificate:** a finite cell decomposition is proved complete and a Lyapunov inequality proves every admissible non-tie cell enters a correct routing cone within the frozen horizon; a numerical non-hit is insufficient.
24. **Scalar-to-target geometry bridge:** the same routing-cone potential used in the central lemma; no separate representation theorem is permitted.
25. **Parameter-boundary behavior:** `n=1` is trivial routing; as `l=n` the MoE advantage disappears; as separation tends to zero, `delta` and source resource bounds diverge; exact router ties require an explicit source-consistent tie rule.
26. **Strongest Reviewer-2 attack:** the source assumption quantifies over every population input and all later iterates; finite-sample SGD cannot certify that universal event without a second uniform-convergence or dynamical-stability theorem.
27. **Kill condition:** no finite decisive falsifier represents the distribution-level event; universal routing needs a second nonstandard bridge; later work already proves the same joint dynamics; or the strongest result is only a toy router calculation.
28. **Confidence with evidence basis:** medium for problem importance and dependency cut, low for tractability; FT06 identifies the exact bridge and FT07--FT08 show why load balance alone is insufficient.

## R4-C03 — Entropy-shift detection as a certificate for beneficial unlabeled adaptation

1. **ID:** `R4-C03`.
2. **Source theorem/phenomenon:** FT15 gives no-shift martingale control and betting regret but leaves an accuracy-improvement theorem open; FT14 obtains target-error certificates using richer localized discrepancy tests.
3. **Exact ML problem:** determine whether the one-dimensional entropy distribution used by a native TTA monitor can certify that an entropy-matching parameter update will not increase target classification risk.
4. **Source-native setting:** binary probabilistic classifier, labeled source sample, unlabeled source holdout, streaming unlabeled target covariates, covariate shift with invariant conditional label law, and one POEM-style entropy-CDF matching update.
5. **Access model:** source labels during training; source/target covariates and classifier probabilities at test time; no target labels or target-risk oracle.
6. **Quantified parameters:** source calibration error `alpha`, entropy-CDF Wasserstein gap `rho`, update step `eta`, smoothness `L`, sample sizes `n_s,n_t`, confidence `tau`, and target risk.
7. **Source conclusion:** the monitor controls false alarms under no entropy shift and learns the betting variable with sqrt-time regret; accuracy gains are empirical.
8. **Exact unresolved residual:** entropy-distribution detectability is not connected to the sign of target-risk change.
9. **Proposed central lemma:** for every calibrated source classifier under invariant `P(Y|X)`, if the target entropy CDF differs by `rho` and the POEM update has norm at most `eta`, then target risk changes by at most `-c eta rho^2 + C(alpha eta + L eta^2)` while no detected shift yields a no-harm bound.
10. **Full candidate theorem signature:** uniformly over all source/target laws satisfying the stated observable/calibration/smoothness conditions, with probability at least `1-tau`, one bounded entropy-matching update obeys the above risk inequality, and repeated accepted updates have cumulative excess risk bounded by the FT15 betting regret plus concentration. This statement is unproved.
11. **Why central:** without a sign link between entropy transport and risk, the monitor detects only a prediction-statistic change and cannot justify adaptation.
12. **One-sentence paper story:** Existing unlabeled TTA can detect entropy shift, but the target would show when that signal licenses a no-harm update because entropy transport aligns with conditional-risk descent.
13. **Source-backed downstream implication:** FT15 supplies sequential detection/regret and FT14 supplies the comparison showing what a valid target-error certificate must achieve.
14. **Natural witness:** covariate shifts that reweight easy and hard subpopulations while retaining the source label mechanism.
15. **CPU validation possibility:** an exact two- or four-atom binary distribution with rational classifier probabilities and a scalar parameter update.
16. **Closest work:** FT14 localized discrepancy TDS and FT15 entropy-matching TTA.
17. **Possible collision vocabulary:** unlabeled adaptation safety, entropy-risk alignment, no-harm TTA, detectable shift versus adaptable shift, selective test-time updating.
18. **Positive proof route:** decompose target-risk directional derivative by entropy level; use calibration plus monotone likelihood ordering to align the entropy-transport and risk gradients.
19. **First nonstandard obligation:** prove that the listed source-native conditions determine the sign of the risk derivative.
20. **Complete dependency graph:** martingale detection [FT15] -> **NEW NONSTANDARD entropy-to-risk sign theorem** -> online update composition [standard regret/concentration].
21. **Cheap falsifier:** two target laws on four atoms with identical unlabeled covariate probabilities and identical prediction-entropy multisets but opposite associations between entropy level and classifier correctness.
22. **Falsifier success certificate:** both worlds meet calibration, covariate-shift, smoothness, and observation constraints, yet the same observable update increases risk in at least one, contradicting the uniform sign inequality.
23. **Falsifier failure certificate:** exhaustive algebra proves no pair of laws in the complete minimal atom class can reverse the sign under all Card assumptions; search non-hit is insufficient.
24. **Scalar-to-target geometry bridge:** the entropy-to-risk sign theorem itself; adding group labels, target labels, or localized discrepancy is theorem drift.
25. **Parameter-boundary behavior:** at `rho=0` only no-harm is claimed; at `eta=0` equality holds; at zero calibration error the label-association ambiguity must still be ruled out; infinite samples remove estimation error but not identifiability.
26. **Strongest Reviewer-2 attack:** entropy is invariant to swapping predicted class probabilities and does not identify correctness; source calibration is only an average condition and cannot determine the target risk-gradient sign.
27. **Kill condition:** an exact observation-equivalent pair reverses the risk effect; the theorem needs target labels/group labels/localized discrepancy; or the conditions required to prevent the pair are circular in target risk.
28. **Confidence with evidence basis:** low; the source explicitly leaves the theorem open, while FT14 indicates a richer statistic is normally needed for certification.
