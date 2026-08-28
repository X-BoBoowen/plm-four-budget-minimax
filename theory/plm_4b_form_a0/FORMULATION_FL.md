# PLM-4B-FL — Sharper Minimax Lower-Bound Formulation Card

Status: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED AS A RESULT`.

## 1. Exact theorem

There exist universal constants `c,C,rho_0>0` such that for every sufficiently large `n` and every `rho in (0,rho_0]` with `rho^2>=C n^-1/2`, the frozen minimax experiment on the legal mixed face

\[
(a,s;b,t)=(\rho,0;0,\rho)
\]

satisfies

\[
m(n,(\rho,0),(0,\rho))\ge c\{n^{-1/2}+\rho^2\}.
\]

The mirror theorem with `(a,s;b,t)=(0,rho;rho,0)` is required for a two-sided four-budget story but is not inferred automatically.

## 2. Quantifiers

`There exist universal constants`; `for all large n and all legal rho`; `there exist finite bounded class pairs F_mu,F_pi and tailored classes G_mu,G_pi` inside the specified `H_n` budgets such that `inf_hat-theta sup_P E|hat-theta-beta|` has the displayed lower bound. The learner receives the same class access as in (A.2).

## 3. Nonempty regime

Take `rho=n^-1/16`. Then the current upper is `Theta(rho^2)`, the Appendix A.1 lower is only `Theta(rho^3)`, and both dominate `q`. Singleton-thickening and bounded sparse classes witness nonempty budget sets.

## 4. Canonical-model match

Exact frozen observations, PLM law, scalar target, constant conditional treatment-residual variance, bounded functions/variables, four budgets, class-tailored learner access, and expected absolute loss.

## 5. Current closest theorem

- Gu (2026), Proposition 2.3, proves `q+delta_a,mu delta_a,pi+delta_s^2` for a shared sparse class and one stochastic radius.
- Jin--Mackey--Syrgkanis (2025), Theorems 3.1/3.2, prove product-radius lower bounds in anchored nuisance-estimate models under binary or Gaussian treatment restrictions.
- Jin--Syrgkanis (2026) gives general anchored linear-functional lower bounds.

None realizes one nuisance through an `H_n` approximation budget and the other through an independent `H_n` stochastic budget in (A.2).

## 6. Exact improved term

Raise `rho^3` (`a t^2`) to `rho^2` (`a t`) on G12. The mirror raises `s^2b` to `s b`.

## 7. Improvement ratio

`Theta(rho^-1)=Theta(n^1/16)` on the decisive sequence.

## 8. ML significance

It would show that the remaining first-order cross-type error is information-theoretically unavoidable, establishing a sharp limit for arbitrary pairs of black-box nuisance learners.

## 9. Surprising insight

Even though stochastic learner error is usually squared by balancing, it would remain first-order when multiplied by an approximation ball belonging to the opposite nuisance.

## 10. Assumptions

Only a hard subclass of the frozen model. Sparse/Walsh structure is allowed solely to witness a lower bound, never as an upper-theorem assumption.

## 11. Black-box access

The lower experiment must hand the estimator `G_mu={0}` and the finite `G_pi` (or mirror), along with the four budgets, exactly as (A.2) permits. It may not hide the class or deny the estimator ordinary fitting access.

## 12. Observability

The learner sees all tuples, both class descriptions, and `rho`. It does not see the latent mixture index, the selected nuisance truth, or the approximation residual sign.

## 13. Computation

Unrestricted estimators. The claim is statistical minimax, not computational hardness.

## 14. Finite decisive object

Let `phi_1,...,phi_p` be bounded orthonormal Walsh functions. Set `G_mu={0}` and let `F_mu` be a finite signed packing inside the `L2` ball of radius `rho`. Let `G_pi=F_pi` be a finite `k`-sparse signed Walsh family with `k log(p/k)/n` of order `rho^2`. Couple the packing signs in `mu`, `pi`, and a `Theta(rho^2)` shift of `beta`, with bounded discrete `u,epsilon_Y` and constant conditional `E[u^2|X]`. The object is a precise template; its PLM-preserving mixture and divergence certificate are unproved.

## 15. Proposed central lemma

`Mixed-source fuzzy-hypothesis lemma`: the finite template can be coupled so that null/alternative mixtures are `O(1)` apart in Hellinger/chi-square after `2n` samples while their PLM coefficients differ by `c rho^2`, and every member retains the specified approximation/stochastic budgets.

## 16. Published upstream results

- Fuzzy-hypothesis testing reductions and PLM-preserving perturbations: Jin--Syrgkanis (2026), Jin--Mackey--Syrgkanis (2025).
- Sparse-class stochastic-radius estimates and bounded Walsh bases: Gu et al. (2026), Proposition 3.1; Gu (2026), Proposition 2.3.
- Approximation-ball lower constructions: Balakrishnan--Kennedy--Wasserman (2025 version).

## 17. Published downstream reductions

Given a certified pair of close mixtures with target separation, Le Cam/fuzzy-hypothesis conversion to expected absolute risk is standard and `ELEMENTARY-COMPLETE`. Embedding one hard class pair into the outer `sup_F` is immediate.

## 18. Every unproved edge

1. A PLM-preserving finite mixed approximation/stochastic family with `Theta(rho^2)` target separation.
2. Simultaneous realization of `s=0` and `t=rho` without giving away the mixture through the class descriptions.
3. Mixture Hellinger/chi-square control after `2n` samples.
4. The mirror construction or a proof that the same family symmetrizes.

## 19. Proof-obligation DAG

`Frozen model -> Walsh/sparse template -> four-budget membership -> PLM-preserving target shift -> mixture divergence -> standard testing-to-risk conversion -> compare with current upper`.

## 20. Independent-new-bridge count

At least `2`: (i) the hard mixed-source experiment/budget coupling and (ii) the new indistinguishability calculation. The mirror direction is a possible third obligation. Existing anchored theorems do not make either edge `PUBLISHED-EXACT` for `H_n` budgets.

## 21. Easiest falsifier

Construct a source-legal estimator with `o(rho^2)` risk on the entire mixed face, or show that any proposed finite family with `G_mu={0}` necessarily reveals enough about the outcome approximation direction to estimate `beta` at `O(q+rho^3)`. Failure of the family to attain both the critical radius and mixture closeness also kills FL.

## 22. Boundary cases

- `rho^2~q`: the theorem reduces to the parametric boundary and offers no gap closure.
- replacing `s=0` by `s=t=rho`: Gu's shared-class lower already gives `rho^2`, so that boundary is not new.
- binary/Gaussian noise subclasses cannot be substituted unless they also obey all frozen boundedness and class-budget quantifiers.
- the mirror face is not a corollary because the PLM coefficient experiment is algebraically asymmetric in outcome and treatment regressions.

## 23. Collision risk

Moderate. Anchored-radius lower bounds have the desired product shape, and the 2026 TAME paper has a shared-class sparse lower, but neither has the native four-budget class-access experiment. The danger is that a careful conditioning argument makes FL a corollary—or proves the proposed family impossible.

## 24. ICLR story

Potentially strong only with both mirror faces or a structural explanation of their asymmetry: “why approximation uncertainty defeats stochastic-error squaring.” A single isolated hard sequence is below the desired full characterization.

## 25. Strongest reject sentence

“The lower bound requires both a new budget-realizing PLM family and a new mixture-indistinguishability proof; citing anchored-radius fuzzy hypotheses does not bridge the random black-box learnability budget in the source experiment.”

## Generation disposition

`FAIL SINGLE-BRIDGE GATE; INACTIVE`. No kernel authority requested.
