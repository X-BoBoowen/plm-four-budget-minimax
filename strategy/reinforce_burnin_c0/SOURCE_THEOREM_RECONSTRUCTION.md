# RBF-C0 Source-Theorem Reconstruction

## Audit status and evidence rule

This is a theorem-level reconstruction under the frozen RBF-C0 budget. A
search result, abstract, citation index, or reference-list mention is used only
as a locator. Collision and noncollision judgments below come from the nine
successfully opened primary full texts and their relevant appendices. No
novelty claim is made.

## 1. Robertson et al. (NeurIPS 2025): exact source endpoint

**Setting.** Finite-horizon, undiscounted, tabular MDP; stage-dependent
softmax policies; one online trajectory per episode; bounded rewards. The
learner has no model, generative oracle, exact gradient, exploration bonus,
regularizer, or known optimal policy.

**Algorithm.** Algorithm 2 samples one length-`H` trajectory and applies the
ordinary return-to-go score-function update. In the `H=1` specialization it is
exactly Algorithm 1: for sampled arm `A_t`,

`theta_{t+1}(a)=theta_t(a)+eta (1{a=A_t}-pi_t(a)) R_t(A_t)`.

The input learning rate is any fixed `eta>0`; it does not decay with time.

**Qualitative theorem stack.** Lemma 4.1 proves every arm is sampled
infinitely often almost surely; Theorem 4.2 proves bandit global convergence
without a unique-reward assumption. Lemma 5.1 lifts infinite visitation to
every reachable state-action pair. Theorem 5.2 proves almost-sure convergence
of finite-horizon REINFORCE values to optimal values. The RL lift is a
qualitative backward induction: later-stage value convergence makes the
return process at an earlier stage eventually close to its limiting bandit
reward.

**Appendix-E endpoint.** Theorems E.1--E.3 establish an
`O(log T/T)` average-gap rate only after a sufficiently large random time.
The proof introduces an eventual progress-dominates-noise time; the
nonstationary bandit step additionally takes a time after which
`|r_t(a)-r(a)|<=Delta/3`; the MDP step takes stagewise times after which
`||Q_h^{pi_t}(s,.)-Q_h^*(s,.)||_infty<=Delta/3`. None of these times receives
a deterministic parameter-explicit high-probability quantile. The constants
`C`, the random `tau`, and the stagewise `tau_h,tau'_h` remain implicit.

**What is and is not proved.** The source proves that every fixed constant
learning rate eventually works, and gives a rate conditional on an
unquantified eventual regime. It does not prove a uniform finite-sample law in
`H,S,A,R,eta,p_*,Delta_*,L_init,delta`, does not state a high-probability
burn-in quantile, and does not explain the full finite-time tradeoff across
small, moderate, and large `eta`.

Primary source: <https://papers.neurips.cc/paper_files/paper/2025/file/17a84369cf6e2803101294b5d74dd92c-Paper-Conference.pdf>.

## 2. Mandatory closest works

### Klein, Weissmann, and Döring (ICLR 2024)

The paper studies finite-horizon tabular softmax PG without regularization in
both simultaneous and backward dynamic variants. Its exact-gradient results
use controlled small steps. Its sampled-gradient high-probability result
(Theorem 4.1 and stopping-time Lemma D.9) couples sampled iterates to exact
ones using a learning rate shrinking with the prescribed run length and a
large batch. It therefore supplies a finite-time concentration architecture,
but not the unmodified one-trajectory, arbitrary-fixed-rate algorithm of
Residual A. Relation: **adjacent, not direct/equivalent**.

Primary source: <https://arxiv.org/pdf/2310.02671>.

### Labbi, Tiapkin, Mangold, and Moulines (ICLR 2026)

Algorithm 1 uses discounted infinite-horizon MDPs, an `f`-softargmax map,
coupled `f`-divergence regularization, projection, truncated rollouts, and
independent batches. Theorem 4.3 and Corollaries 4.4--4.6 give expected
regularized last-iterate rates under an explicit small-step condition. These
results show that parameterization and regularization can change exponential
versus polynomial constants, but they do not analyze the same learner or
burn-in. Relation: **adjacent/incomparable**.

Primary source: <https://arxiv.org/pdf/2601.12604>.

### Mei, Xiao, Szepesvari, and Schuurmans (ICML 2020)

Algorithm 1 uses the exact policy gradient in a discounted infinite-horizon
tabular MDP. Theorem 4 gives an `O(1/t)` rate for a specified small constant
step and a full-support initial-state distribution; constants depend on the
minimum optimal-action probability along the trajectory. Theorems 9--10 give
matching asymptotic lower behavior. There is no trajectory noise and no
random burn-in quantile. Relation: **ancestor/adjacent**.

Primary source: <https://proceedings.mlr.press/v119/mei20b/mei20b.pdf>.

### Li et al. (COLT 2021)

For exact-gradient softmax PG in a discounted infinite-horizon, three-action
hard MDP, Theorem 1 gives an iteration lower bound containing `1/eta` and a
doubly severe state/effective-horizon dependence. It is not a stochastic
finite-horizon REINFORCE theorem, but it is decisive parameter-sanity evidence
that vanishing steps cannot have bounded transients. Relation to Residual A:
**adjacent lower-bound lineage**. Relation to Residual B: **supports the
small-eta objection but does not by itself refute the frozen finite-horizon
schema**.

The PMLR extended abstract includes Yuantao Gu; arXiv v3 lists Gen Li, Yuting
Wei, Yuejie Chi, and Yuxin Chen. This version-level author-list discrepancy is
recorded rather than silently normalized.

Primary sources: <https://proceedings.mlr.press/v134/li21b/li21b.pdf> and
<https://arxiv.org/pdf/2102.11270>.

### Lu, Aghaei, Raj, and Vaswani (RLC 2024)

The exact method uses Armijo line search. The stochastic method uses
exponentially decreasing steps and an on-policy parallel importance-sampling
estimator; its bandit and tabular-MDP guarantees are expectation statements.
It removes some oracle-like tuning but changes the schedule and estimator.
Relation: **adjacent, not the native interface**.

Primary source: <https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_35.pdf>.

## 3. Robertson's material ancestors

### Mei et al., “Stochastic Gradient Succeeds for Bandits”

Algorithm 1 is the same single-sample stochastic gradient bandit update. With
a problem-specific small constant step, Theorem 5.5 gives an expected
`O(1/t)` rate whose constant contains the random quantity
`c=inf_t pi_t(a*)`. Theorem 5.1 is almost-sure global convergence under a
no-ties assumption. It supplies quantitative progress/noise machinery only in
the small-step bandit regime; it does not give a high-probability arbitrary-
rate burn-in quantile.

Primary source: <https://arxiv.org/pdf/2402.17235>.

### Mei et al., “Small Steps No More” (NeurIPS 2024)

Algorithm 1 is again the same bandit update. Theorem 2 proves almost-sure
global convergence for any constant learning rate. Theorem 3 obtains an
average `O(log T/T)` rate only for `T` after a sufficiently large `tau`, with
an implicit constant. The paper explicitly lists multi-stage finite-time
characterization and the learning-rate tradeoff as future work. This is the
closest bandit ancestor, but it leaves exactly the quantitative arbitrary-rate
transient unresolved.

Primary source: <https://papers.nips.cc/paper_files/paper/2024/file/8815c983a1f46b477fe4fbf7042a3ba3-Paper-Conference.pdf>.

### Zhang et al., “Sample Efficient Reinforcement Learning with REINFORCE”

Theorem 6 gives an anytime high-probability sublinear regret result for a
discounted MDP using softmax policies, log-barrier regularization, a phased
doubling construction, decaying steps, and growing rollout truncation. It is
important ancestry for stopping/high-probability analysis, but it is not
unmodified constant-rate finite-horizon REINFORCE.

Primary source: <https://arxiv.org/pdf/2010.11364>.

## 4. Forward-citation check

The frozen exact-title “cited by” search found no material primary forward
paper that could be read and compared. A visible Connected Papers record
reported `0 Citations` on the execution date; that page is a locator index,
not theorem evidence. Labbi et al. (2026) did not contain “Robertson” in its
full text. This is **not** evidence of novelty or proof of zero citations.

## 5. Collision verdict

No successfully read work states the same combination of:

- finite-horizon undiscounted tabular MDP;
- unmodified, single-trajectory, no-baseline softmax REINFORCE;
- every fixed constant `eta>0`;
- an explicit high-probability quantile for the source's eventual regime; and
- a parameter-explicit finite-sample average-gap conclusion.

Thus Residual A is not killed by a direct or equivalent collision within the
frozen evidence set. The result is a **field-level noncollision judgment, not
a novelty claim**. Residual B is separately invalidated by parameter sanity;
no prior-work collision is needed for that conclusion.
