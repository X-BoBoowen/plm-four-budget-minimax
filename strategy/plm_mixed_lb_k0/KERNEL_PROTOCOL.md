# PLM-MIXED-LB-K0 Kernel Protocol

## Frozen status

- Phase: `PLM-MIXED-LB-K0 — ONE-FACE UNIFIED FUZZY-HYPOTHESIS LOWER-BOUND KERNEL`.
- Freeze time: `2026-08-14T11:52:13.2780309+08:00` (Asia/Shanghai).
- Status: `FROZEN BEFORE SUPPLEMENTAL SEARCH, PROGRAMMATIC ENUMERATION, BUDGET CERTIFICATION, TARGET-SEPARATION PROOF, OR MIXTURE-DIVERGENCE CALCULATION`.
- This protocol may not be overwritten. Any correction must be an appended amendment stating the reason, time, and all construction, falsifier, divergence, computation, and search evidence already observed.
- The complete-file SHA-256 is recorded in `DECISION_LOG.md` immediately after creation.

## 1. Authority and controlling hashes

The scientific model remains Gu--Yin--Cai--Fan (2026), arXiv:2606.06368v1, Appendix A.1, expected absolute risk with `2n` i.i.d. tuples.

- controlling PDF: `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD`;
- TAME forward PDF: `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446`;
- A0 protocol: `FE79D8E4A4CEA75BCF22370929044DA5EBA1CF94B7DF4AAF00DDE113F3B3AA31`;
- frozen model: `4369F82EA0A252545A94490848C8FF3CBB25C18F9170B55F3E0C23C94B003B76`;
- bracket reconstruction: `111E04328F0D51F255FA321442ADE2187E38B3F2FBF910F9DCB77FA73BA58786`;
- gap lattice: `D6E9162C4F9CE70A8FF381CEC1BF05070CA67DA54EE2E73A36F466D2A7FA064F`;
- historical FL formulation: `FD91BC1D505BB74B706B66C6A2D302F2BA57640DF851D8B56EEA0980D966068E`;
- A0 final selection: `E0E2A73948DFD54A9B7AEFBEF5E5678F23BD74FD867D7903BA9868016D10C311`;
- decision log through D-0186: `8383D47E9328D328728746A0A09B2440A507F3B9DECC78E2AA91A06C34CAEC5A`;
- controlling project state: `344304ACEC9B734A752C4CAF950165E3E46AAF09C5DE9C9807FEF29CD24DC75C`.

The PI reclassification in D-0187 authorizes this new kernel but does not revive `PLM-4B-FL`.

## 2. Core target

Let

\[
\rho=\rho_n=n^{-1/16},\qquad N=2n.
\]

The Core target is to certify universal `c>0` and `n_0` such that, for every `n>=n_0`,

\[
m\bigl(n,(\rho,0),(0,\rho)\bigr)\ge c\rho^2.
\]

No mirror-face claim is part of the Core. Only after a complete Core certificate may the same frozen construction be checked for the optional range `rho^2>=C n^-1/2`, `0<rho<=rho_0`.

## 3. Unique construction grammar

No alternative grammar may be introduced after freeze.

- Covariate dimension: `d=1`; `X` is uniform on `[0,1]`.
- Constants: `alpha=1/64`, `gamma=alpha rho`, and `Delta=gamma rho=alpha rho^2`.
- Dictionary size: `p=ceil(exp(4N rho^2))`; sparsity `k=1`.
- Dictionary: the first `p` nonconstant dyadic Walsh functions `phi_1,...,phi_p`, with `phi_j in {-1,+1}` and `E phi_j phi_l=1{j=l}`.
- Public outcome classes:
  \[
  G_\mu=\{0\},\qquad
  F_\mu=\{0\}\cup\{\sigma\rho\phi_j:j\in[p],\ \sigma\in\{-1,+1\}\}.
  \]
- Public propensity classes:
  \[
  F_\pi=G_\pi
  =\{\sigma\gamma\phi_j:j\in[p],\ \sigma\in\{-1,+1\}\}.
  \]

The learner knows `rho`, `alpha`, `p`, the Walsh dictionary, and all four class descriptions before seeing data. It does not know the latent `j`, `sigma`, nuisance truths, or target label.

## 4. Frozen bounded residual grammar

For every component, set `pi(x)=sigma gamma phi_j(x)` and draw

\[
\Pr(T=t\mid X=x)=\frac{1+t\pi(x)}2,\qquad t\in\{-1,+1\}.
\]

Given `(X=x,T=t)`, draw

\[
\Pr(Y=y\mid X=x,T=t)
=\frac{1+y\{\beta t+\mu(x)\}}2,
\qquad y\in\{-1,+1\}.
\]

Thus `u=T-pi(X)` and `epsilon_Y=Y-beta T-mu(X)`. Gaussian, shifted-Rademacher, continuous, or any other residual grammar is forbidden after freeze.

## 5. Frozen null and alternative priors

Both priors put weight `1/(2p)` on every `(j,sigma) in [p] x {-1,+1}` and use the same public experiment.

- Null component:
  \[
  \beta_0=0,\quad
  \mu_{0,j,\sigma}=\sigma\rho\phi_j,\quad
  \pi_{j,\sigma}=\sigma\gamma\phi_j,\quad
  v=1-\gamma^2.
  \]
- Alternative component:
  \[
  \beta_1=\Delta,\quad
  \mu_{1,j,\sigma}=0,\quad
  \pi_{j,\sigma}=\sigma\gamma\phi_j,\quad
  v=1-\gamma^2.
  \]

No component-specific public class, support size, dictionary, or residual rule is allowed.

## 6. Membership obligations

Every positive signal requires all ten independent certificates:

`B1` common/public `F_mu`; `B2` `G_mu={0}`; `B3` approximation radius at most `rho`; `B4` stochastic critical radius zero; `B5` common/public `F_pi=G_pi`; `B6` propensity approximation radius zero; `B7` localized propensity critical-radius condition at most `rho`; `B8` uniform boundedness; `B9` all PLM moment/constant-variance conditions; `B10` nonempty `P(F_mu,F_pi)`.

An upper-budget inequality may be strict. Attainment is not required by `H_n`.

## 7. Target-separation obligation

Every null component has `beta=0`; every alternative component has

\[
|\beta-\beta_0|=\Delta=\alpha\rho^2.
\]

Separation must hold componentwise, not only after averaging over the prior.

## 8. Frozen divergence route

The sole divergence route is chi-square to the common one-sample reference law

\[
Q_\Delta(X\in dx,T=t,Y=y)
=\nu_1(dx)\frac{1+\Delta t y}{4},
\]

followed by the triangle inequality in total variation between the two `N=2n` fuzzy mixtures. The audit must:

1. write exact component likelihood ratios;
2. average diagonal and off-diagonal Walsh interactions;
3. average both latent signs exactly;
4. derive a uniform analytic chi-square bound;
5. check every denominator and exponent at `rho=n^-1/16`;
6. convert to total variation and then expected absolute loss.

No KL substitution, component-wise closeness argument, or unproved Taylor truncation may replace this route.

## 9. Falsifier-first order

Before accepting any divergence certificate, audit in order:

1. public outcome-direction leakage under `s=0`;
2. joint legality of `b=0,t<=rho`;
3. preservation of `E[epsilon_Y|X,T]=0` under `Delta`;
4. constant conditional treatment variance;
5. boundedness and probability nonnegativity;
6. recovery of the latent coordinate from public classes and `2n` tuples;
7. low-order moment separation;
8. unavoidable `n rho^4` or larger mixture-divergence terms;
9. a source-backed estimator with uniform `o(rho^2)` risk on the face.

A complete falsifier stops the positive route. A search non-hit does not support it.

## 10. Exact, certified, and heuristic labels

- Closed-form finite sums, elementary inequalities, and symbolic identities proved in the evidence files are `EXACT`.
- Bounds with explicit constants and verified hypotheses are `CERTIFIED`.
- Floating-point or Monte Carlo checks are `HEURISTIC` and cannot support Terminal A.
- Solver failure, timeout, numerical overflow, or absence of a found witness is never mathematical evidence.

## 11. Computation rule

No computation is required by the frozen route. If a program is later used, failure tests and exact small cases must be written before the implementation, and every output must be classified under Section 10. Programs may only check the frozen algebra; they may not search for another grammar.

## 12. Collision budget

After freeze, at most eight additional primary full texts may be inspected, limited to fuzzy-hypothesis semiparametric lower bounds, PLM-preserving perturbations, structure-agnostic approximation/stochastic mixed bounds, sparse-Walsh localized complexity, and 2025--2026 forward citations of Gu/TAME/Jin--Syrgkanis. A direct same-model, same-loss, same-face theorem triggers Terminal D. A non-hit gives no novelty credit.

## 13. Stopping and terminal rules

- Stop at **Terminal A** only if B1--B10, componentwise `Omega(rho^2)` separation, `O(1)` mixture divergence, and the Le Cam embedding into the frozen minimax quantifiers are all certified by the one construction.
- Stop at **Terminal B** if an exact legal estimator or analytic obstruction falsifies the Core conjecture itself.
- Stop at **Terminal C** if the frozen family cannot be certified or refuted, including an unresolved material inequality.
- Stop at **Terminal D** if a primary theorem directly covers the Core target.

The only legal terminal strings are:

1. `PLM MIXED-FACE LOWER KERNEL SIGNAL — UNIFIED FINITE MIXTURE CERTIFIES OMEGA(RHO^2); REQUEST FULL PROOF AND NOVELTY AUTHORITY`;
2. `PLM MIXED-FACE CORE CONJECTURE FALSIFIED — KILL EXACT LOWER LINEAGE`;
3. `PLM MIXED-FACE CONSTRUCTION INCONCLUSIVE — PARK WITHOUT CREDIT`;
4. `PLM MIXED-FACE CORE COLLIDES WITH EXISTING THEOREM — CLOSE AS RESOLVED`.

## 14. Prohibited drift

No mirror face, FU, new estimator, squared risk, anchored oracle, hidden class description, smoothness, shared-basis theorem assumption, alternate residual grammar, second hard-family route, full paper proof, experiment section, novelty claim, progress increase, replacement family, or automatic successor is authorized.

## Observation state at freeze

The FORM-A0 authority files and the controlling Gu/TAME PDFs had been read to preserve typing and select the permitted binary residual/Walsh grammar. D-0187 had been recorded. No supplemental source had been retrieved; no symbolic or numerical program had been written or run; no budget item had been certified; no likelihood-ratio or mixture-divergence result had been entered into the project evidence; and no terminal evidence had been observed or recorded.
