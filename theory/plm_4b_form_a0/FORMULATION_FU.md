# PLM-4B-FU — Sharper Estimator Formulation Card

Status: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED AS A RESULT`.

## 1. Exact theorem

There exists a universal `C` such that, for every `n`, every legal `(a,s),(b,t) in [0,1]^2`, every pair `F_mu in H_n(a,s), F_pi in H_n(b,t)`, and tailored supplied classes `G_mu,G_pi`, an estimator `hat theta_FU` based only on the `2n` frozen-model tuples, the two classes, and the four numerical budgets satisfies

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
\mathbb E_{P^{2n}}|\widehat\theta_{FU}-\beta(P)|
\le C\{n^{-1/2}+(a+s^2)(b+t^2)+\min(s,t)^2\}.
\]

The estimate may be clipped to `[-3,3]`. No asymptotic-normality claim belongs to this theorem.

## 2. Quantifiers

`For all n,budgets,F_mu,F_pi,G_mu,G_pi` satisfying the frozen definitions, `there exists one budget-aware measurable estimator`, followed by `sup_P` expected absolute loss. The estimator cannot depend on the unknown `P,mu,pi` or realized approximation residuals.

## 3. Nonempty regime

The theorem is decision-changing already on G12: `(a,s;b,t)=(x,0;0,x)` with `x=n^-1/16`, where the target is `q+x^3` and the best current upper is `q+x^2`. The mirror G13 is equally required by the global quantifier.

## 4. Canonical-model match

Exact: `2n` i.i.d. tuples, scalar PLM coefficient, constant conditional treatment-residual variance, bounded variables/functions, two independent black-box classes, four `H_n` upper budgets, and expected absolute error. Sample splitting or cross-fitting is allowed.

## 5. Current closest theorem

Gu (2026), arXiv:2607.21541v1, Corollaries 2.2 and 3.2. TAME-1 matches the shared-class three-budget problem; TAME-2 gives `min{a(b+t)+(a+s)^2, b(a+s)+(b+t)^2}` for two learners in consistent regimes. Neither gives the target four-budget envelope.

## 6. Exact improved term

On the live faces, replace the first-order cross terms `a t` and `s b` by `a t^2` and `s^2 b`, respectively, without worsening `q`, `ab`, or `min(s,t)^2`.

## 7. Improvement ratio

G12 and G13 improve by `Theta(x^-1)=Theta(n^1/16)`. G14 improves the forward upper from `x^4` to the lower-envelope `x^5`, again by `Theta(x^-1)`.

## 8. ML significance

It would completely characterize how approximation bias from one arbitrary black-box learner interacts with stochastic learnability of the other, deciding whether cross-type first-order propagation is avoidable without structure.

## 9. Surprising insight

Approximation error would behave as if it were multiplied by the *squared* stochastic radius of the opposite learner, even though approximation residuals have no projection orthogonality and the learners need not share a class.

## 10. Assumptions

Only the frozen Appendix A.1 assumptions. No smoothness, sparsity, shared basis/class, Gaussianity, binary treatment, pilot oracle, or first-stage calibration assumption.

## 11. Black-box access

The estimator can fit/query `G_mu,G_pi`, use their difference classes in empirical minimax objectives, use the four known upper budgets, split/cross-fit the tuples, and clip the scalar output. It cannot inspect `mu,pi` or their best approximants.

## 12. Observability

All inputs are data, supplied hypothesis classes, and declared budgets. A cancellation rule that branches on an unobserved approximation residual direction is forbidden.

## 13. Computation

Information-theoretic. The theorem may use exact empirical minimax solutions over the supplied classes; no polynomial-time claim is made. A paper-level efficient implementation would be downstream, not part of this formulation.

## 14. Finite decisive object

A bounded Walsh design with one singleton-plus-`L2`-thickening learner and one finite sparse learner, instantiated in both mirror orientations. On this object, a candidate coupled calibration rule must certify `O(a t^2+s^2b+q)` or exhibit an unavoidable `Omega(a t+s b)` residual. This is a bounded kernel design only; it was not executed.

## 15. Proposed central lemma

`Two-sided approximation–stochastic transduction lemma`: construct a data-defined pair of cross-fitted edited score components whose joint PLM error decomposition simultaneously bounds the two mixed residuals by

\[
C\{a t^2+s^2 b+s^2t^2+\min(s,t)^2+q\}
\]

uniformly over arbitrary `G_mu,G_pi`, while preserving conditional mean-zero noise terms.

## 16. Published upstream results

- Appendix A.1 model and lower envelope: Gu--Yin--Cai--Fan (2026), Theorem A.1.
- One-sided empirical balancing/SADE: their Theorem 2.1.
- One-learner and two-learner TAME editing: Gu (2026), Theorem 3.1 and Corollaries 2.2/3.2.
- Standard DML product control.

## 17. Published downstream reductions

If the stated uniform expected-risk inequality holds, comparison with Theorem A.1 is elementary and produces a matching minimax characterization. Model selection consequences follow by algebra. No new lower bound is required.

## 18. Every unproved edge

1. A coupled score construction that uses both classes without conditioning on unobserved residuals.
2. A new cancellation identity for `a t` and `s b` across different classes.
3. Uniform empirical-process/remainder control retaining the squared opposite stochastic radius.
4. Feasibility/nonexplosion of both edited components under one sample split.

## 19. Proof-obligation DAG

`Frozen model -> existing TAME components -> new coupled construction -> new cross-type cancellation -> uniform remainder theorem -> elementary clipping/integration -> published lower comparison`.

## 20. Independent-new-bridge count

At least `2`, conservatively: (i) construction/cancellation and (ii) uniform four-budget remainder control. Under the protocol's non-merging rule, construction, cancellation identity, and risk analysis are separate, so the strict count is `3`. This exceeds the single-bridge bar.

## 21. Easiest falsifier

On G12, choose an `L2`-thickened singleton outcome class and a finite exactly-realizable propensity class. Show either that any data-defined edited outcome score retains an `Omega(a t)` term, or that making it smaller forces dependence on the unknown outcome approximation direction. A certified lower bound of `Omega(q+a t)` kills FU.

## 22. Boundary cases

- `b~1,t=0`: must reduce to the 2606 SADE rate `q+a+s^2`.
- shared class and `s=t`: must agree with TAME-1 `q+ab+s^2` up to dominated products.
- `a=b=0`: must agree with TAME-2 `q+min(s,t)^2`.
- either nuisance exact: must be parametric.
- near-degenerate treatment variance is excluded only by the frozen `v>=1/3`, not by a stronger overlap assumption.

## 23. Collision risk

High adjacency, no direct collision found. TAME supplies the editing architecture and closes all non-mixed faces; this makes an attempted FU likely either a nontrivial TAME extension or a direct corollary only after adding forbidden alignment assumptions.

## 24. ICLR story

Potentially strong: “the exact four-budget law of black-box semiparametric error propagation.” It reaches the floor only if one theorem handles both mirror mixed faces under the native model.

## 25. Strongest reject sentence

“The proposed theorem hides three inventions—an estimator, a cross-class cancellation identity, and a uniform risk proof—behind one ‘two-sided calibration lemma’; existing TAME does not supply the missing mixed approximation–stochastic step.”

## Generation disposition

`FAIL SINGLE-BRIDGE GATE; INACTIVE`. No kernel authority requested.
