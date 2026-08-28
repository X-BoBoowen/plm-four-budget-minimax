# PLM Four-Budget Program Primary-Source Ledger

Audit cutoff: `2026-08-14`.

Verdict language is theorem-relative. `No direct collision identified` is
not a novelty or priority claim.

## Controlling sources

### S1 — Gu, Yin, Cai, Fan (2026), arXiv:2606.06368v1

- **Title:** *Optimally Taming Biases in Black-Box Models for Efficient
  Semiparametric Estimation*.
- **Primary record:** [arXiv v1](https://arxiv.org/abs/2606.06368), submitted
  4 June 2026; arXiv DOI `10.48550/arXiv.2606.06368`.
- **Exact results:** Theorem 2.1; Theorem 3.1 and Proposition 3.1; Appendix
  Theorem A.1.
- **Native model/access:** bounded PLM coefficient, constant conditional
  treatment residual variance, `2n` tuples, public class-tailored black-box
  learners, known budget indices.
- **Quantifiers/loss:** Appendix A.2 takes the outer supremum over public
  outcome/propensity class pairs, then minimax expected absolute coefficient
  loss over legal distributions.
- **Four budgets:** yes, separately `a,s,b,t` in Appendix A.1.
- **Upper:**
  `q + min{a+s^2,(a+s)(b+t)}`.
- **Lower:**
  `q+(a+s^2)(b+t^2)+(s wedge t)^2`.
- **O/P terms:** neither `t(a wedge t)` nor `s(b wedge s)` appears.
- **Proof mechanism:** SADE plus DML for the upper; L-infinity-ball and sparse
  linear hard classes for the lower.
- **Collision:** direct collision for the native experiment, its anchored
  lower package, and two source upper candidates. The paper explicitly calls
  Appendix A.1 `full but non-matching` and a starting point for future work;
  it is not a collision for the matching complete characterization.

### S2 — Gu (2026), TAME, arXiv:2607.21541v1

- **Title:** *Optimal Use of a Black-Box Learner in Semiparametric
  Estimation*.
- **Primary record:** [arXiv v1](https://arxiv.org/abs/2607.21541), submitted
  23 July 2026; DOI `10.48550/arXiv.2607.21541`.
- **Exact results:** Theorem 3.1, Corollary 3.2; for the one-class case,
  Corollary 2.2 and Proposition 2.3.
- **Assumptions:** bounded PLM law; reference class in HCS; bounded initial
  estimates independent of the inference split; small stochastic radius;
  Corollary 3.2 additionally assumes total nuisance errors sum to `o(1)`.
- **Quantifiers/loss:** high-probability oracle/estimator inequalities, not
  the Appendix-A.2 outer class-pair expected-L1 minimax lower problem.
- **Budgets:** Corollary 3.2 separates approximation/stochastic coordinates
  through total errors `delta_mu=a+s`, `delta_pi=b+t`.
- **Upper:**
  `q + min{a(b+t)+(a+s)^2, b(a+s)+(b+t)^2} + o(q)` in the asymptotic
  specialization; Theorem 3.1 gives branchwise oracle inequalities.
- **Lower:** a one-shared-class matching result `q+ab+r^2`; no full
  four-budget lower.
- **O/P terms:** not stated as minimax lower mechanisms.
- **Proof mechanism:** transductive adversarial moment-calibrated editing.
- **Collision:** the most dangerous upper-architecture near-collision. The
  prospective program must not claim the O/R idea or `W`-order upper as new.
  TAME does not state or routinely imply the two new class-complexity lower
  orientations or the complete global minimax law.

### S3 — Jin and Syrgkanis (2026), arXiv:2512.17341v2

- **Title:** *Sharp Structure-Agnostic Lower Bounds for General Linear
  Functional Estimation*.
- **Primary record:** [arXiv v2](https://arxiv.org/abs/2512.17341), revised
  5 January 2026; DOI `10.48550/arXiv.2512.17341`.
- **Exact results:** Theorems 6.1 and 6.2; Theorem 7.5 and Remark 7.1.
- **Assumptions:** fixed anchored training/target laws; two L2 nuisance
  uncertainty radii not smaller than parametric scale; density, modulation,
  perturbation-invariance, and derivative nondegeneracy conditions; quantile
  minimax loss. Theorem 6.1 assumes an affine generalized-regression score;
  6.2 adds curvature.
- **Lower:** `q+epsilon_gamma epsilon_alpha` in the affine case and an
  additional `epsilon_gamma^2` under non-affine curvature.
- **PLM specialization:** Theorem 7.5 is an expected conditional covariance
  numerator lower, not the coefficient itself, under anchored total radii.
- **Budgets/O/P:** no four approximation/stochastic class-complexity budgets
  and neither capacity-truncated orientation.
- **Proof mechanism:** sequential invariant perturbations and fuzzy
  hypotheses.
- **Collision:** method ancestor and product-radius lower, not a direct or
  routine derivation. Mapping a stochastic HCS budget into a fixed anchored
  L2 truth-neighborhood is a new hard-class/interface construction, not
  constant substitution.

### S4 — Jin, Mackey, Syrgkanis (2025), NeurIPS 2025 / arXiv:2507.02275v3

- **Title:** *It's Hard to Be Normal: The Impact of Noise on
  Structure-Agnostic Estimation*.
- **Primary records:** [arXiv v3](https://arxiv.org/abs/2507.02275) and
  [NeurIPS OpenReview](https://openreview.net/forum?id=IRtGJNgVYk).
- **Exact results:** Theorem 3.1 (binary-treatment PLM), Theorem 3.2
  (Gaussian barrier), Theorem 4.1 and ACE results.
- **Assumptions/access:** fixed nuisance estimates with two unobserved L2
  error levels; quantile minimax neighborhoods; binary or distributionally
  restricted treatment noise depending on theorem.
- **Binary lower:** `q + epsilon_1^2 + epsilon_1 epsilon_2` up to fixed
  overlap constants.
- **Budgets/O/P:** total anchored errors, not public class approximation plus
  stochastic complexity; no `t(a wedge t)` or `s(b wedge s)`.
- **Proof mechanism:** anchored fuzzy hypotheses; higher-order cumulant
  moments for separate non-Gaussian positive results.
- **Collision:** closest PLM-coefficient lower ancestor, but no routine map
  to the native four-budget experiment. The K2 families must separately
  certify class membership and statistical capacity.

## Important adjacent sources

### S5 — Balakrishnan, Kennedy, Wasserman (2023/2025), arXiv:2305.04116v2

Theorems 1--2 give matching first-order bounds for quadratic and expected
conditional covariance functionals in anchored structure-agnostic
neighborhoods, primarily squared risk. This is the foundational framework and
fuzzy-hypothesis ancestor, but the target, loss, access, and two-total-radius
interface differ. [Primary record](https://arxiv.org/abs/2305.04116).

### S6 — Gu (2025), COLT open problem

The PMLR note identifies structure-agnostic PLM minimax risk and the role of
variance as open. It is motivation, not a theorem collision.
[Primary PMLR record](https://proceedings.mlr.press/v291/gu25b.html).

### S7 — Liu, Mukherjee, Robins (2026), arXiv:2606.22391v1

The paper proves asymptotic inadmissibility of first-order estimators for two
monotone-bias functionals and separately retains rate optimality for expected
conditional covariance. It uses anchored SA models and scaled MSE, not the
PLM coefficient/four-budget law.
[Primary record](https://arxiv.org/abs/2606.22391).

### S8 — Bonvini, Kennedy, Dukes, Balakrishnan (2024), arXiv:2405.08525v2

Proposition 2 and later results study ATE in pure/hybrid SA classes with
additional smoothness and MSE/inference goals. Added smoothness and the ATE
target prevent direct derivation.
[Primary record](https://arxiv.org/abs/2405.08525).

### S9 — van der Laan, Luedtke, Carone (2025), arXiv:2411.02771v2

Theorems 2--3 prove calibrated-DML expansions and doubly robust asymptotic
normality under calibration/projection/rate assumptions. This is an inference
theorem, not a native class-pair minimax lower.
[Primary record](https://arxiv.org/abs/2411.02771).

### S10 — Yu, Mukherjee, Banerjee, Ritov (2026), AISTATS 2026

The paper uses data replication to undersmooth a single black-box regression
for smooth functional estimation, with theory for Nadaraya--Watson and random
features plus Lepski adaptation. It neither studies the PLM coefficient nor a
four-budget minimax class.
[Primary OpenReview record](https://openreview.net/forum?id=hE0fklpjVk).

## Source-ledger conclusion

The source upper architecture and anchored lower ingredients are heavily
pre-populated. The remaining differentiated theorem object is narrow and
precise: the two independent capacity-truncated class-complexity lower
orientations and their combination with the source terms into the same M1
four-budget minimax law. No direct/routine collision was identified through
the cutoff; this wording is not a priority claim.

