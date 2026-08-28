# G07 Proof-Dependency Audit

**Audit date:** 2026-08-08  
**Anchor:** Golowich and Moitra, *The Role of Inherent Bellman Error in Offline Reinforcement Learning with Linear Function Approximation*, RLJ 1 (2024), 302--341.  
**Page convention:** page numbers below are PDF pages in the official RLJ PDF. Equation and lemma numbers are the authors' numbers.

## 1. Where the upper-bound square root actually enters

The target assumptions are fixed at Assumption 2.1 / Eqs. (1)--(3) (PDF pp. 5--6), the offline data model in Assumption 2.3 and the feature-mean coverage coefficient in Definition 2.2 (PDF p. 7). The relevant proof chain is:

1. **Low IBE to smoothed policy evaluation.** Lemma B.1 (PDF p. 18; proof pp. 19--20) uses the IBE approximation, a barycentric spanner and Gaussian convolution to show that the expected next feature under a perturbed linear policy is approximately linear. Its error contains
   \[
   C\,\varepsilon_{BE}d^{3/2}\left(\sqrt{d\log\!\frac{d}{\varepsilon_{BE}\sigma}}+\frac1\sigma\right).
   \]
   Corollary B.2, Eq. (10) (PDF p. 18), turns this into approximate Bellman restricted closedness with error \(\zeta_\sigma\); Corollary B.3, Eq. (11) (PDF pp. 18--19), propagates it into approximate linear policy evaluation.
2. **The singular term has a precise source.** In the proof of Lemma B.1, Eq. (12) is the uniform IBE approximation, Eq. (13) selects the spanner, Eq. (14) differentiates a Gaussian convolution, and Eq. (15) bounds the mismatch. Lemma B.4 (PDF pp. 21--22), especially Eq. (20), converts a uniformly \(\varepsilon_{BE}\)-accurate scalar approximation into a gradient approximation of order \(\varepsilon_{BE}\sqrt d/\sigma\). This differentiation of an approximately known, nonsmooth greedy/max backup is the first structural source of the inverse smoothing scale.
3. **The algorithm cannot send \(\sigma\) to a constant for free.** Definition C.1 (PDF p. 22) sets
   \[
   \eta=\beta\max\{T^{1/2}d^{-1/4},\,T\varepsilon_{BE}^{1/2}\},\qquad
   \sigma=\eta/(T\beta),
   \]
   so \(\sigma\ge \sqrt{\varepsilon_{BE}}\). The ExpFTPL regret bound in Theorem C.6 and Lemma C.7 (PDF pp. 29--30) contains the opposing stability/perturbation terms \(\eta^{-1}(2BH)^2T+\eta\sqrt d\).
4. **The theorem proof exposes the balance.** In the proof of Theorem 3.1 (PDF pp. 30--32), Eq. (36) invokes \(1/\sigma\le1/\sqrt{\varepsilon_{BE}}\); Eqs. (37)--(40) combine critic, performance-difference and actor regret terms; Eq. (41) substitutes \(\zeta_\sigma\). Thus \(\varepsilon_{BE}/\sigma\), balanced with perturbation/stability at \(\sigma\asymp\sqrt{\varepsilon_{BE}}\), yields the displayed \(\widetilde O(\sqrt{\varepsilon_{BE}})\) dependence.

### Does the proof use global optimality of the comparator?

No. Theorem 3.1 is uniform over any covered comparator \(\pi^\star\). In Eqs. (37)--(40), \(\pi^\star\) is inserted only as a comparator in policy evaluation, the performance-difference identity and online-learning regret. No Bellman optimality condition, one-step-deviation inequality, advantage sign, or occupancy property specific to a globally optimal policy is invoked.

### What must change for a linear upper bound?

A linear result under the same assumptions cannot be obtained by tightening constants in the current chain. It must eliminate or bypass at least one of the following dependencies:

- Lemma B.4's \(1/\sigma\) loss when extracting policy-evaluation structure from an approximate greedy backup;
- the need to smooth the max-induced linear policy at scale \(\sigma\);
- the ExpFTPL stability tradeoff that prevents taking \(\sigma\) arbitrarily large or small;
- the reduction from optimal control to evaluation of an arbitrary perturbed-policy sequence, which discards the comparator's global optimality.

A successful proof would therefore need a new optimality-aware structural lemma or a different algorithm/reduction. The existing proof does **not** establish that the square root is unavoidable for an optimal comparator; it establishes that the present arbitrary-comparator smoothing route pays it.

## 2. How the lower-bound construction creates the square root

Appendix D begins on PDF p. 32. The positive-IBE construction sets \(L=1/\sqrt{\varepsilon_{BE}}\) (even) and uses \(H=d=2\), four actions, the states and features in Eq. (42) (PDF p. 33), and hidden bits
\(b_{rew}, b_{init},\{b_{\ell,e}\}_{\ell\in[L],e\in\{0,1\}}\). The bit-dependent transitions from \(t_1\) feed either the visible \(s_2^{\ell\varepsilon_{BE}}\) chain or shifted hidden \(t_{2,e}^{(\ell-b_{\ell,e})\varepsilon_{BE}}\) states. Rewards are exactly linear with \(\theta_2^r=(1-2b_{rew},1/R)\), \(R=16\).

- Lemma D.1 (PDF pp. 33--34) verifies IBE at most \(2\varepsilon_{BE}\) and boundedness with \(B=\sqrt2\).
- The dataset on PDF p. 35 contains only \((s_1,1)\), \((s_1,0)\) and \((s_2^{L\varepsilon_{BE}},0)\) samples. Its distribution is independent of all hidden bits used adversarially later.
- The comparator is the zero-perturbation linear policy induced by \(w_1^\star=(1,1-2b_{init})\), \(w_2^\star=(0,1)\). Its expected features are aligned with the dataset covariance, giving coverage \(\sqrt6\) and \(\sqrt3\), while its value is
  \[
  V_1^{\pi^\star}(t_1)=\frac{\alpha}{R}\frac{(L+1)\varepsilon_{BE}}2=\Theta(\sqrt{\varepsilon_{BE}}).
  \]
- Because the algorithm's output distribution is identical for every hidden-bit assignment, Lemma D.2 (PDF pp. 35--38) selects the bits after fixing that output distribution. Cases 1--3 and Eqs. (48)--(53) create a loss proportional to \(L\varepsilon_{BE}=\sqrt{\varepsilon_{BE}}\). Case 3 uses the shifts \(b_{\ell,e}\) to telescope positive changes in the algorithm's action probabilities.

The square root is therefore not a notation artifact: it is generated by packing \(L\) individually \(O(\varepsilon_{BE})\) hidden perturbations while keeping the observed dataset law fixed.

## 3. Why the covered comparator is not optimal

The paper explicitly states this on PDF p. 4 and poses G07 as the resulting open problem. The construction also reveals the exact mechanism:

- At every visible state \(s_2^\zeta\), the comparator \(w_2^\star=(0,1)\) chooses action 0 and receives \(\alpha\zeta/R\).
- But action 1 has feature \(\alpha(1,0)\) and action 3 has \(\alpha(-1,0)\). Depending on \(b_{rew}\), one of these actions receives reward \(\alpha\), strictly larger than \(\alpha\zeta/R\) for \(0\le\zeta\le1\), \(R=16\).
- Thus the comparator is deliberately confined to the dataset-covered second feature direction. A truly optimal policy exploits the first feature direction, which the stage-2 dataset covariance does not cover.

This is stronger than merely observing that a different first-step branch might be better: the stated comparator is already suboptimal at the second step on its own visited visible branch.

### The actual optimal policy in this family

Writing \(s=1-2b_{rew}\), backward induction gives an explicit optimal Markov policy:

- at every \(s_2^\zeta\), take action 1 when \(b_{rew}=0\) and action 3 when \(b_{rew}=1\); its value is \(\alpha\);
- at every \(t_{2,b}^\zeta\), take action 0 when \(b_{rew}=0\) and action 1 when \(b_{rew}=1\); its value is \(\alpha[1+s(1-2b)\zeta/R]\);
- at \(t_1\), the visible action \(b_{init}\) has value \(\alpha\), while action \(1-b_{init}\) has value
  \[
  \alpha\left[1+\frac{s\varepsilon_{BE}}{2RL}\sum_{\ell=1}^L(b_{\ell,1}-b_{\ell,0})\right].
  \]
  Hence choose the hidden action exactly when the bracketed correction is positive, the visible action when it is negative, and either in a tie.

Every such optimal policy has a nonzero first coordinate in its expected stage-2 feature (\(\alpha s\) in the displayed greedy choices), whereas the dataset's stage-2 covariance spans only the second coordinate. This makes the optimal policy uncovered under Definition 2.2 and pinpoints why the theorem's covered \(\pi^\star\) was chosen to be suboptimal.

## 4. Why forcing optimality is a real construction problem

Four constraints collide in the existing gadget:

1. **Coverage:** making the optimal policy choose action 1 or 3 gives its stage-2 expected feature a nonzero first coordinate, outside the rank-one dataset covariance generated by \(\phi_2(s_2^{L\varepsilon_{BE}},0)\).
2. **Indistinguishability:** adding stage-2 data in that first coordinate exposes rewards whose sign is \(1-2b_{rew}\), and sampling hidden \(t\)-states can expose the shift bits \(b_{\ell,e}\). Those are the adversary's source of indistinguishable instances.
3. **Low IBE in constant dimension:** the carefully paired visible and hidden features are what make Eq. (43) and the \(\varepsilon_{BE}\) comparison in Lemma D.1 work with \(d=2\). Arbitrary reward shifts, action duplication or branch suppression can break that uniform max-backup approximation.
4. **A \(\sqrt{\varepsilon_{BE}}\) value gap:** suppressing the first-coordinate actions enough to make the covered comparator optimal can also remove the hidden sign/telescoping mechanism or reduce the accumulated gap below \(L\varepsilon_{BE}\).

No one-line reward shift repairs all four: an action-independent shift preserves action ordering; an action-dependent shift generally changes the linear reward parameter and the greedy-backup geometry; collecting the missing feature direction threatens the hidden-bit argument. A new lower bound would need to make the optimal policy's *occupancy feature* covered while leaving enough optimal action/value information unobserved to retain indistinguishability.

## 5. Artifact-versus-phenomenon verdict

| Question | Finding |
|---|---|
| Is the upper \(\sqrt{\varepsilon_{BE}}\) merely an algebraic looseness? | No. It follows from a localized \(\varepsilon_{BE}/\sigma\) derivative loss plus a genuine smoothing/stability tradeoff. |
| Is it proved information-theoretically necessary for arbitrary covered comparators? | Yes, by Theorem 4.1. |
| Is it proved necessary for a globally optimal covered comparator? | No. The lower comparator is intentionally nonoptimal. |
| Does optimality already enter the upper proof in a hidden way? | No. The proof treats the comparator as arbitrary. |
| Can the optimal-comparator fork be settled by a cosmetic proof edit or trivial lower-bound tweak? | No evidence supports that. Both branches require a new structural argument. |

**Dependency conclusion:** the fork is technically genuine. The current evidence supports neither “proof artifact” nor “known information-theoretic phenomenon” for the globally optimal comparator. It isolates exactly one missing bridge: exploit global optimality to avoid the smoothing derivative loss, or construct an indistinguishable low-IBE family whose globally optimal policy remains feature-covered.
