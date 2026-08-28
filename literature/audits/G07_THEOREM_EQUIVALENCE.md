# G07 Cross-Formulation Theorem-Equivalence Audit

**Audit date:** 2026-08-08.  
**Target fork:** finite-horizon offline RL with known linear features, Golowich--Moitra Assumption 2.1 low inherent Bellman error $\varepsilon_{BE}$, Definition 2.2 feature single-policy coverage, and a **globally optimal** covered comparator. Does the value loss scale as $O(\varepsilon_{BE})$ or is $\Omega(\sqrt{\varepsilon_{BE}})$ unavoidable?

The same words “Bellman error,” “completeness,” and “partial coverage” denote non-equivalent objects across this literature. Each record below therefore keeps the error norm, squaring convention, comparator and data model explicit.

## 1. Munos (2005)

| Field | Audit value |
|---|---|
| Citation | Rémi Munos, *Error Bounds for Approximate Value Iteration*. |
| Formal publication status | AAAI 2005, pp. 1006--1011. |
| Definition of approximation/misspecification | Per-iteration AVI residual $\epsilon_n=TV_n-V_{n+1}$. |
| Norm and whether the parameter is squared | Weighted $L_p$ norm or $L_\infty$ norm; $\epsilon$ is a norm, not a squared norm. |
| Function/feature class | General state-value approximation class. |
| Data access model | Approximate dynamic programming / supervised approximation oracle, discounted MDP; not a fixed offline transition dataset. |
| Coverage/concentrability assumption | Assumption A1 smooth transitions or A2 discounted future-state concentrability, uniformly over arbitrary policy sequences. |
| Comparator | Optimal policy. |
| Is comparator globally optimal? | Yes. |
| Realizability/completeness assumptions | Uniform control of every AVI projection residual. |
| Algorithmic or information-theoretic result | Algorithmic error propagation. |
| Theorem number | Theorem 1; also classical Eq. (2). |
| Exact rate in approximation error | Linear: $\limsup_n\|V^*-V^{\pi_n}\|\le 2\gamma(1-\gamma)^{-2} C^{1/p}\epsilon$ (with the corresponding A1/A2 norm). |
| Sample and horizon dependence | Discounted effective-horizon factor $(1-\gamma)^{-2}$; no offline finite-sample term. |
| Computational guarantee | Conditional on the approximation operator. |
| Can assumptions be mapped to Golowich--Moitra? | No. Uniform all-policy-sequence concentrability / an AVI oracle is much stronger than one covered comparator in a fixed dataset. |
| Can conclusion be mapped to the target fork? | No. It establishes a planning/projection result, not learnability from anchor-style offline data. |
| Relation | `STRICTLY-STRONGER` assumptions on access/coverage; conclusion `INCOMPARABLE`. |
| Mapping or separation argument | The stronger route observes or controls Bellman backups throughout value iteration. G07 is precisely about extracting the same robustness from a dataset that covers only one policy. |

## 2. Munos and Szepesvári (2008)

| Field | Audit value |
|---|---|
| Citation | Rémi Munos and Csaba Szepesvári, *Finite-Time Bounds for Fitted Value Iteration*. |
| Formal publication status | JMLR 9(27):815--857, 2008. |
| Definition of approximation/misspecification | Inherent Bellman residual $d_{p,\mu}(T\mathcal F,\mathcal F)=\sup_{f\in\mathcal F}\inf_{g\in\mathcal F}\|g-Tf\|_{p,\mu}$. |
| Norm and whether the parameter is squared | Weighted $L_p$ norm; unsquared. |
| Function/feature class | General bounded state-value class $\mathcal F$. |
| Data access model | Sampling-based FVI with a generative model and i.i.d. regression samples at each iteration; discounted infinite horizon. |
| Coverage/concentrability assumption | Assumption A2 discounted-average concentrability $C_{\rho,\mu}$ takes a supremum over arbitrary policy sequences. |
| Comparator | Optimal policy. |
| Is comparator globally optimal? | Yes. |
| Realizability/completeness assumptions | Approximate closure of all $Tf$ in weighted $L_p$. |
| Algorithmic or information-theoretic result | Finite-sample algorithmic upper bound. |
| Theorem number | Theorem 2; proof Eq. (25). |
| Exact rate in approximation error | $\|V^*-V^{\pi_K}\|_{p,\rho}\le 2\gamma(1-\gamma)^{-2}C_{\rho,\mu}^{1/p}d_{p,\mu}(T\mathcal F,\mathcal F)+\epsilon$. |
| Sample and horizon dependence | Polynomial samples for target additive $\epsilon$; effective horizon through $(1-\gamma)^{-1}$. |
| Computational guarantee | Depends on regression over $\mathcal F$ and generative access. |
| Can assumptions be mapped to Golowich--Moitra? | No. It assumes repeated generative sampling and all-policy future-state concentrability. |
| Can conclusion be mapped to the target fork? | No. The error is weighted closure for the FVI sampling distribution, not the anchor's sup-norm linear greedy-backup IBE under single-policy data coverage. |
| Relation | `STRICTLY-STRONGER` data/coverage; otherwise `INCOMPARABLE`. |
| Mapping or separation argument | The linear result is a valid sanity check but its assumptions directly eliminate the coverage--misspecification interaction that creates G07. |

## 3. Zanette et al. (2020)

| Field | Audit value |
|---|---|
| Citation | Andrea Zanette, Alessandro Lazaric, Mykel Kochenderfer and Emma Brunskill, *Learning Near Optimal Policies with Low Inherent Bellman Error*. |
| Formal publication status | ICML 2020, PMLR 119:10978--10989. |
| Definition of approximation/misspecification | The same linear greedy Bellman-backup IBE family used by the anchor (anchor Assumption 2.1 cites this work). |
| Norm and whether the parameter is squared | Uniform absolute error; unsquared $\mathcal I$. |
| Function/feature class | Stagewise linear $Q$ classes. |
| Data access model | Online episodic interaction and active exploration (ELEANOR). |
| Coverage/concentrability assumption | No fixed offline coverage requirement; the learner collects informative data. |
| Comparator | Optimal policy. |
| Is comparator globally optimal? | Yes. |
| Realizability/completeness assumptions | Low IBE; bounded features/parameters (Assumption 1). |
| Algorithmic or information-theoretic result | Algorithmic upper and information-theoretic lower. |
| Theorem number | Theorems 1 and 2. |
| Exact rate in approximation error | Regret $\widetilde O(\sum_h d_h\sqrt K+\sum_h\sqrt{d_h}\,\mathcal I K)$; matching $\Omega(\sum_h\sqrt{d_h}\,\mathcal I K)$. Linear in unsquared IBE. |
| Sample and horizon dependence | Online regret over $K$ episodes; horizon summed stagewise. |
| Computational guarantee | The global optimism program is statistically efficient but not generally computationally tractable. |
| Can assumptions be mapped to Golowich--Moitra? | The IBE definition maps; the data model does not. |
| Can conclusion be mapped to the target fork? | No. Online exploration can query feature directions absent from the offline data. |
| Relation | `INCOMPARABLE`. |
| Mapping or separation argument | It proves the exponent can be linear when data acquisition is adaptive, strengthening the case that the offline single-policy restriction is the operative difficulty rather than the IBE definition alone. |

## 4. Uehara and Sun (2022)

| Field | Audit value |
|---|---|
| Citation | Masatoshi Uehara and Wen Sun, *Pessimistic Model-based Offline Reinforcement Learning under Partial Coverage*. |
| Formal publication status | ICLR 2022 poster; arXiv:2107.06226. |
| Definition of approximation/misspecification | Model error in a transition-model class; headline guarantee assumes the true model belongs to the class. |
| Norm and whether the parameter is squared | Likelihood / average model discrepancy; not the anchor IBE parameter. |
| Function/feature class | General model class, with low-rank and factored specializations. |
| Data access model | Fixed offline transition data. |
| Coverage/concentrability assumption | Partial coverage via model-relative condition numbers / density-ratio quantities. |
| Comparator | Any policy covered by the data; optimal if it is covered. |
| Is comparator globally optimal? | Allowed, but not required. |
| Realizability/completeness assumptions | Ground-truth **model realizability**. |
| Algorithmic or information-theoretic result | CPPO PAC upper bound. |
| Theorem number | Theorem 1 and specializations. |
| Exact rate in approximation error | No positive-IBE rate; main theorem is realizable-model statistical error. |
| Sample and horizon dependence | PAC rate controlled by model complexity, partial coverage and powers of $H$. |
| Computational guarantee | Optimization over the model/confidence class; tractability is class-dependent. |
| Can assumptions be mapped to Golowich--Moitra? | No. Low IBE does not imply that an entire transition model is realizable or estimable. |
| Can conclusion be mapped to the target fork? | No positive-$\varepsilon_{BE}$ conclusion exists. |
| Relation | `STRICTLY-STRONGER` representationally; `ADJACENT-ONLY` for G07. |
| Mapping or separation argument | Model realizability removes precisely the ambiguity that anchor-style value completeness permits. |

## 5. Xie et al. (2021)

| Field | Audit value |
|---|---|
| Citation | Tengyang Xie, Ching-An Cheng, Nan Jiang, Paul Mineiro and Alekh Agarwal, *Bellman-consistent Pessimism for Offline Reinforcement Learning*. |
| Formal publication status | NeurIPS 2021. |
| Definition of approximation/misspecification | Approximate $Q^\pi$ realizability $\varepsilon_{\mathcal F}$ and policy completeness $\varepsilon_{\mathcal F,\mathcal F}$ measured as mean-squared errors. |
| Norm and whether the parameter is squared | **Squared $L_2$ errors.** Therefore $\sqrt{\varepsilon_{\mathcal F}}$ is linear in root-mean-square error, not a square-root degradation relative to an unsquared norm. |
| Function/feature class | General bounded value class $\mathcal F$ and policy class $\Pi$; linear specialization. |
| Data access model | Fixed i.i.d. offline transitions, discounted MDP. |
| Coverage/concentrability assumption | Bellman-error transfer coefficient $C(d^\pi;\mu,\mathcal F,\pi)$; single-comparator adaptable. |
| Comparator | Any $\pi\in\Pi$. |
| Is comparator globally optimal? | Yes if $\pi^*\in\Pi$, but not required. |
| Realizability/completeness assumptions | Approximate realizability and approximate policy completeness over $\Pi$. |
| Algorithmic or information-theoretic result | Theorem 3.1 is computationally inefficient; PSPI is oracle-efficient under additional policy-class structure. |
| Theorem number | Theorem 3.1; Theorem 4.1 / Corollary 5 for PSPI. |
| Exact rate in approximation error | On-support term includes $\sqrt{C_2(\varepsilon_{\mathcal F,\mathcal F}+\varepsilon_{\mathcal F})}/(1-\gamma)$; computational variant has a weaker cube-root/statistical tradeoff. |
| Sample and horizon dependence | $O(\sqrt{C_2\log(|\mathcal F||\Pi|)/n}/(1-\gamma))$ plus misspecification and off-support terms. |
| Computational guarantee | Not end-to-end polynomial for the anchor's perturbed-linear policy class. |
| Can assumptions be mapped to Golowich--Moitra? | Only after anchor Corollary B.2 constructs approximate policy completeness for a smoothed/perturbed policy class. That construction itself incurs $\varepsilon_{BE}/\sigma$. |
| Can conclusion be mapped to the target fork? | No. Substitution reproduces the anchor's square-root tradeoff; it does not exploit global optimality of the comparator. |
| Relation | `INCOMPARABLE`; not exponent-equivalent. |
| Mapping or separation argument | A square root of MSE must be compared to a root error. The remaining $\sqrt{\varepsilon_{BE}}$ comes from mapping low IBE to policy completeness, not from Xie et al.'s notation. |

## 6. Zanette, Wainwright and Brunskill (2021)

| Field | Audit value |
|---|---|
| Citation | *Provable Benefits of Actor-Critic Methods for Offline Reinforcement Learning*. |
| Formal publication status | NeurIPS 2021. |
| Definition of approximation/misspecification | Bellman restricted closedness: $\sup_{Q,\pi}\inf_{Q'}\|Q'-T^\pi Q\|_\infty\le\nu_h$. |
| Norm and whether the parameter is squared | Sup norm, unsquared $\nu_h$. |
| Function/feature class | Linear action-value classes and softmax actor policies. |
| Data access model | Fixed offline transition data. |
| Coverage/concentrability assumption | Comparator-dependent feature uncertainty $U(\pi;\alpha)$ / single-policy feature coverage. |
| Comparator | Arbitrary comparator, including $\pi^*$. |
| Is comparator globally optimal? | Allowed, not required. |
| Realizability/completeness assumptions | Closedness under Bellman **evaluation for every actor policy and every $Q$**. |
| Algorithmic or information-theoretic result | Polynomial-time PACLE upper bound and matching statistical lower bound in the exact case. |
| Theorem number | Theorem 1, Eq. (13); Theorem 2. |
| Exact rate in approximation error | Additive $\sum_h\nu_h$ (linear in unsquared error) plus uncertainty and optimization error. |
| Sample and horizon dependence | Uncertainty behaves as coverage$/\sqrt n$; $H$ enters through stagewise sums. |
| Computational guarantee | Sequence of second-order programs; tractable. |
| Can assumptions be mapped to Golowich--Moitra? | No in general. Restricted closedness quantifies over all policies; low IBE only controls the greedy policy induced by the backed-up linear function. |
| Can conclusion be mapped to the target fork? | No. The stronger closure is exactly what anchor Lemma B.1 attempts to synthesize approximately through smoothing. |
| Relation | `STRICTLY-STRONGER`. |
| Mapping or separation argument | Under mild feature richness, restricted closedness is close to / implies linear-MDP structure. It excludes the weak low-IBE instances central to G07. |

## 7. Foster et al. (2022)

| Field | Audit value |
|---|---|
| Citation | Dylan Foster, Akshay Krishnamurthy, David Simchi-Levi and Yunzong Xu, *Offline Reinforcement Learning: Fundamental Barriers for Value Function Approximation*. |
| Formal publication status | COLT 2022 extended abstract; full arXiv:2111.10919. |
| Definition of approximation/misspecification | Exact $Q$-function realizability without Bellman completeness. |
| Norm and whether the parameter is squared | No positive approximation parameter in the core lower bound. |
| Function/feature class | General / constant-dimensional linear value classes. |
| Data access model | Offline transitions. |
| Coverage/concentrability assumption | Even all-policy concentrability can hold. |
| Comparator | Optimal policy / nontrivial policy learning. |
| Is comparator globally optimal? | Yes for the optimization goal. |
| Realizability/completeness assumptions | Realizability only; deliberately lacks completeness. |
| Algorithmic or information-theoretic result | Information-theoretic exponential/state-size lower bound. |
| Theorem number | Main lower-bound theorems in the full version. |
| Exact rate in approximation error | Not an $\varepsilon_{BE}$ exponent theorem. |
| Sample and horizon dependence | Polynomial in state size or exponential in structural parameters is necessary. |
| Computational guarantee | Information-theoretic impossibility. |
| Can assumptions be mapped to Golowich--Moitra? | No; low IBE is an additional approximate-completeness structure absent here. |
| Can conclusion be mapped to the target fork? | No; it does not distinguish linear versus square-root low-IBE bias. |
| Relation | `ADJACENT-ONLY`. |
| Mapping or separation argument | It motivates why a closure assumption matters but neither upper- nor lower-bounds the anchor class. |

## 8. Zhan et al. (2022)

| Field | Audit value |
|---|---|
| Citation | Wenhao Zhan, Baihe Huang, Audrey Huang, Nan Jiang and Jason Lee, *Offline Reinforcement Learning with Realizability and Single-policy Concentrability*. |
| Formal publication status | COLT 2022, PMLR 178:2730--2775. |
| Definition of approximation/misspecification | Approximation of regularized value $v^*_\alpha$ and density ratio $w^*_\alpha$ in weighted $L_1$ (Appendix A), plus optimization error. |
| Norm and whether the parameter is squared | Unsquared $L_1$ approximation errors, but Theorem 16 places their aggregate inside a square root. |
| Function/feature class | Primal value class $\mathcal V$ and dual density-ratio class $\mathcal W$. |
| Data access model | Discounted offline RL with i.i.d. initial-state and transition samples. |
| Coverage/concentrability assumption | Single-policy density-ratio realizability/boundedness. |
| Comparator | Regularized optimal policy $\pi^*_\alpha$; corollary competes with unregularized $\pi^*_0$. |
| Is comparator globally optimal? | Yes for the corresponding regularized/unregularized objective. |
| Realizability/completeness assumptions | Realizability of both value and density-ratio/Lagrange classes; no IBE mapping. |
| Algorithmic or information-theoretic result | Primal-dual algorithm; robustness extension. |
| Theorem number | Theorem 16 and Corollary 18. |
| Exact rate in approximation error | $O((1-\gamma)^{-1}\sqrt{(\varepsilon_{opt}+\varepsilon_{\alpha,app})/(\alpha M_f)})$ plus statistical error; not linear in IBE. |
| Sample and horizon dependence | Polynomial under bounded classes; discounted horizon. |
| Computational guarantee | Convex-concave case is tractable; otherwise oracle/parameterization dependent. |
| Can assumptions be mapped to Golowich--Moitra? | No. Low IBE does not realize a uniformly bounded density-ratio class over the model ambiguity set. |
| Can conclusion be mapped to the target fork? | No. Error variables concern value/occupancy approximation, not greedy Bellman closure. |
| Relation | `INCOMPARABLE`. |
| Mapping or separation argument | The density-ratio assumption supplies information about the optimal policy that Definition 2.2 feature coverage alone need not supply. |

## 9. Nguyen-Tang and Arora (2023)

| Field | Audit value |
|---|---|
| Citation | Thanh Nguyen-Tang and Raman Arora, *On Sample-Efficient Offline Reinforcement Learning: Data Diversity, Posterior Sampling, and Beyond*. |
| Formal publication status | NeurIPS 2023. |
| Definition of approximation/misspecification | Approximate $Q^\pi$ realizability $\xi_h$ plus general restricted Bellman closedness $\nu_h$ over soft-policy iterates. |
| Norm and whether the parameter is squared | Sup norm, unsquared; theorem aggregates $K\sum_h(\nu_h^2+b\nu_h)$ and $K\sum_h\xi_h$. |
| Function/feature class | General bounded $\mathcal F$ and induced soft-policy class. |
| Data access model | Offline episodic data. |
| Coverage/concentrability assumption | Data diversity $C(\pi;\epsilon_c)$, bounded above by standard single-policy concentrability. |
| Comparator | Any policy, including optimal. |
| Is comparator globally optimal? | Allowed, not required. |
| Realizability/completeness assumptions | Restricted closedness for every induced soft policy; stronger than low IBE. |
| Algorithmic or information-theoretic result | Version-space, regularized-optimization and posterior-sampling algorithms. |
| Theorem number | Theorems 1--3; Proposition 1 states the clean no-misspecification rate. |
| Exact rate in approximation error | Displayed misspecification enters through $\widetilde\zeta_{msp}/\lambda+\bar\nu+\xi_1$; optimizing $\lambda$ generally creates a square-root tradeoff. The clean $\widetilde O(K^{-1/2})$ statement assumes $\nu=\xi=0$. |
| Sample and horizon dependence | Unified no-misspecification rate $\widetilde O(Hb\sqrt{\widetilde d\,C/K})$. |
| Computational guarantee | Different oracle requirements for the three methods. |
| Can assumptions be mapped to Golowich--Moitra? | Not without the anchor's smoothing reduction, which incurs $\varepsilon_{BE}/\sigma$. |
| Can conclusion be mapped to the target fork? | No; no optimality-specific low-IBE exponent theorem. |
| Relation | `STRICTLY-STRONGER` closure / `INCOMPARABLE` rate. |
| Mapping or separation argument | Its policy completeness quantifier removes the max-operator nonsmoothness that generates the anchor's structural loss. |

## 10. Zhou (2024)

| Field | Audit value |
|---|---|
| Citation | Angela Zhou, *Reward-Relevance-Filtered Linear Offline Reinforcement Learning*. |
| Formal publication status | AISTATS 2024, PMLR 238:3025--3033. |
| Definition of approximation/misspecification | Approximate Bellman completeness in $L_2(\mu_h)$ for a reward-relevant sparse feature subspace. |
| Norm and whether the parameter is squared | The paper writes $\|q-T^*q'\|_{\mu_h}^2\le\epsilon$; $\epsilon$ is a **squared** Bellman error. |
| Function/feature class | Linear sparse reward-relevant $Q$ class under a factored transition/conditional-independence model. |
| Data access model | Offline fitted $Q$-iteration. |
| Coverage/concentrability assumption | Restricted-eigenvalue / covariance conditions for the sparse coordinates. |
| Comparator | Optimal policy. |
| Is comparator globally optimal? | Yes. |
| Realizability/completeness assumptions | Causal/decision sparsity and factorization; Proposition 2 makes $\epsilon=O(n^{-1})$. |
| Algorithmic or information-theoretic result | Thresholded-lasso FQI upper bound. |
| Theorem number | Theorem 2 with Proposition 3 in the proof. |
| Exact rate in approximation error | Performance uses $\sqrt\epsilon$ because $\epsilon$ is squared $L_2$ error; hence linear in root Bellman error. |
| Sample and horizon dependence | $O(H\sqrt{|\rho|\log d/n})$ under structural sparsity. |
| Computational guarantee | Polynomial sparse regression/FQI. |
| Can assumptions be mapped to Golowich--Moitra? | No. The sparse factorization and covariance conditions are additional structure not implied by low IBE plus Definition 2.2. |
| Can conclusion be mapped to the target fork? | No. Its apparent square-root exponent is a parameterization artifact and its linear root-error behavior holds only in the structured subfamily. |
| Relation | `STRICTLY-STRONGER` structural assumptions; otherwise `INCOMPARABLE`. |
| Mapping or separation argument | The theorem is evidence that optimality plus extra causal structure can yield linear root-error propagation, not that optimality alone does. |

## 11. Liu, Snyder and Wei (2026)

| Field | Audit value |
|---|---|
| Citation | Haolin Liu, Braham Snyder and Chen-Yu Wei, *On the Complexity of Offline Reinforcement Learning with $Q^\star$-Approximation and Partial Coverage*. |
| Formal publication status | arXiv:2602.12107v2, 7 June 2026; no archival venue found by the audit date. |
| Definition of approximation/misspecification | $Q^\star$-realizability and exact Bellman completeness $T\mathcal F\subseteq\mathcal G$; later confidence-set estimation error. No low-IBE scalar. |
| Norm and whether the parameter is squared | Core lower bound is exact ($0$ approximation error). |
| Function/feature class | Finite $Q^\star$ class; Theorem 1 uses $|\mathcal F|=4$. |
| Data access model | I.i.d. offline tuples; a trajectory-data lower-bound variant is also proved. |
| Coverage/concentrability assumption | Standard density-ratio coverage of the true optimal policy, $C^{\pi^\star}=\Theta(1)$. |
| Comparator | True globally optimal policy. |
| Is comparator globally optimal? | Yes. |
| Realizability/completeness assumptions | Exact $Q^\star$ realizability and exact Bellman completeness. |
| Algorithmic or information-theoretic result | Information-theoretic lower bound plus Ordec decision--estimation framework. |
| Theorem number | Theorem 1; Theorem 2 for the Ordec decomposition. |
| Exact rate in approximation error | No positive-misspecification exponent. Theorem 1 requires $n=\Omega(\epsilon^{-1}\min\{\sqrt{|S|},\Delta^{-2}\})$ despite exact assumptions and $C^{\pi^\star}=O(1)$. |
| Sample and horizon dependence | Trajectory variant includes $\min\{2^H,\sqrt{|S|},\Delta^{-2}\}$. |
| Computational guarantee | Theorem 1 is information-theoretic; Ordec computation can be nontrivial. |
| Can assumptions be mapped to Golowich--Moitra? | No. Its coverage is state-action density-ratio coverage and its Bellman-complete classes are not the anchor's known linear-feature/feature-covariance geometry. Indeed the anchor is learnable at zero IBE, so the classes cannot be nested in the direction needed to close G07. |
| Can conclusion be mapped to the target fork? | No. It proves a different impossibility at $\varepsilon_{BE}=0$, not either exponent branch for $\varepsilon_{BE}>0$. |
| Relation | `INCOMPARABLE`, but gap-critical. |
| Mapping or separation argument | The paper makes “optimal policy covered” unquestionably natural and shows that decision ambiguity can survive exact completeness. A G07 result must therefore isolate the additional role of **linear IBE geometry** rather than claim a generic partial-coverage principle. |

## 12. 2024--2026 theorem screen

| Work | Formal status | Theorem-level disposition |
|---|---|---|
| Golowich & Moitra, *Linear Bellman Completeness Suffices for Efficient Online RL with Few Actions* | COLT 2024 | Exact IBE only and online exploration; `ADJACENT-ONLY`. |
| Jia et al., *Offline RL: Role of State Aggregation and Trajectory Data* | COLT 2024 | Hardness under value realizability without completeness; no positive IBE exponent; `ADJACENT-ONLY`. |
| Nabati et al., *Spectral Bellman Method* | ICLR 2026 | Representation/exploration objective under **zero IBE**; no offline optimal-comparator theorem; `ADJACENT-ONLY`. |
| Liang et al., *Is Pure Exploitation Sufficient in Exogenous MDPs with Linear Function Approximation?* | ICLR 2026 | Appendix C.3 adds $O(K\epsilon_{BE})$ agnostic regret under exogenous anchor-span structure. Online Exo-MDP, not anchor offline class; `STRICTLY-WEAKER` scope / `INCOMPARABLE`. |
| Ke, Zhang & Wang, *Frozen Policy Iteration* | arXiv:2603.00716, 2026 | Online deterministic-dynamics linear $Q^\pi$ realizability; no positive IBE; `ADJACENT-ONLY`. |
| Tkachuk, Szepesvári & Tan, *Trajectory Data Suffices...* | COLT 2026, PMLR 336 | Exact linear $q^\pi$ realizability plus all-policy concentrability/trajectory data; no low-IBE exponent; `INCOMPARABLE`. |
| Ren & Xie, *When Does Trajectory-Level Supervision Permit Efficient Offline RL?* | arXiv:2606.18531, 2026 | Different missing-reward/aggregation misspecification; forward citation but `ADJACENT-ONLY`. |
| *Generalized Linear Markov Decision Process* | ICLR 2026 submission record | Exact structured GLM reward / linear transitions imply a stronger Bellman-complete model; no low-IBE exponent; `STRICTLY-STRONGER` structure. |

Targeted checks of ICLR, NeurIPS, ICML, COLT, ALT, AISTATS, RLC and JMLR for 2024--2026 produced no additional unclassified theorem with all four critical coordinates: anchor IBE, fixed offline data, only one optimal-policy coverage condition, and positive-misspecification exponent.

## Search convergence

- **Pass 1:** exact IBE / approximate linear Bellman completeness / optimal comparator / single-policy coverage terms. New gap-critical result: Liu--Snyder--Wei (2026), classified above; it does not close the exponent fork.
- **Pass 2:** approximate Bellman closure / restricted closedness / fitted value iteration / misspecified or agnostic offline RL / coverage--misspecification interaction. New neighbors: Zhou (2024), Exo-MDP (2026), trajectory-supervision (2026), Tkachuk et al. (2026); all separate at a theorem field above. No new candidate satisfies the target tuple.
- **Author follow-up:** post-anchor public publication lists/CV pages for Noah Golowich and Ankur Moitra, the 2025 Golowich thesis and the authors' COLT companion were checked. No follow-up answers the source-stated fork.

## Terminal equivalence finding

No audited theorem is `EQUIVALENT` or `STRICTLY-STRONGER` **while retaining only the anchor's assumptions**. Linear approximation dependence is known under generative/all-policy access, online exploration, model realizability, Bellman restricted closedness, density-ratio realizability or exogenous/sparse structure. Each such condition removes part of the exact difficulty. The 2026 $Q^\star$ lower bound is important but incomparable. Therefore prior work does **not** close G07.
