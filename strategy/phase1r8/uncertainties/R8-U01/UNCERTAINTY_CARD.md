# Research-Uncertainty Card — R8-U01

1. **Uncertainty ID.** `R8-U01`.
2. **Parent ID and SHA-256.** `R8-O01`; `38C7989540005D4C0C3C3B508F88313E2B68EF30CD1E4BB929BCDB2268692165`.
3. **One-sentence exact uncertainty.** For every finite `N,d,W`, every collection of `L`-smooth `mu`-strongly-convex client losses, and every honest nonanticipating participation law in which every client appears at least once in every `W` consecutive rounds almost surely, does there exist a polynomial-time parent-access server algorithm whose iterates converge to the uniform-objective minimizer?
4. **Inherited inputs and target.** Inputs: “Client index set `[N]`; current model in `R^d`; realized participant set `S_t`; messages/local updates from `i in S_t`; declared per-client weights; server/client algorithmic state and public hyperparameters.” Target: “`F(x)=N^{-1} sum_{i=1}^N f_i(x)` (or fixed declared client weights) and its optimization error/stationarity, evaluated over the clients’ data distributions.”
5. **Exact quantifiers.** `forall N,d,W,L,mu`; `forall` admissible client-loss collections and honest W-recurrent nonanticipating laws; `exists` one polynomial-time algorithm using only the parent input; `forall` randomness/sample paths in the stated convergence sense; limit as `T to infinity` targets the unique minimizer.
6. **Assumptions.** Inherits honest clients, parent messages, smoothness/strong convexity and W-recurrence; adds no probability-law or future-access oracle.
7. **Independent truth/falsity test.** The universal existence statement is mathematically true or false independently of whether either outcome is publishable; falsity requires one admissible loss/law obstruction, truth requires one algorithm valid for the whole class.
8. **Why this is not the full paper.** It is intended as an existence boundary only and excludes rates, stochastic nonconvex losses, finite-sample confidence, optimality, lower bounds and deployment consequences; however its universal algorithmic scope still coincides with the parent’s central unsolved task.
9. **Dependency position.** It is the first identifiability/algorithm-existence question after the frozen native interface, before any rate or statistical lift.
10. **Future decision if true.** A certified true result would justify separately considering a rate-level formulation; no automatic advance.
11. **Mechanism that dies if false.** Universal uniform-objective learnability from W-recurrent realized participation alone would die.
12. **Closest primary theorem.** D01-S01, Assumption 1/Theorem 1, and D01-S03, Lemma 2/Theorem 3, at the loci frozen in Pass 1.
13. **Residual difference.** Same messages/target; broader nonstationary law; no fixed activation probabilities or stationary Markov estimator; universal algorithm-existence conclusion instead of a theorem for a specified algorithm/model.
14. **Standardness risk.** Not mechanically a single identity, but known asynchronous/decentralized optimization results may supply parts; the universal class is too broad for the cheap screen to adjudicate.
15. **Native falsifier class.** An honest W-recurrent participation/loss instance under the exact parent messages; no arbitrary labels or off-support evaluation.
16. **Possible probe type.** `NO LEGAL PROBE TYPE`.
17. **Why other types are inappropriate.** A representative kernel would have to represent the whole nonstationary law class; a central-lemma probe is not isolated; an access falsifier would decide only falsity, not the universal existence task as phrased.
18. **Expected proof obligation.** A noncircular finite structural reduction that is necessary and sufficient for the universal algorithm-existence claim; none is presently source-supported.
19. **Cap concept.** No finite obligation/artifact cap is justified without first narrowing the parent law class, which would be theorem drift.
20. **Forbidden extrapolations.** No claim about novelty, rates, nonconvexity, finite samples, efficient realization, paper floor, Idea status or representativeness.
21. **Pre-signal soft flags.** Full-lineage, quantifier lift, efficient construction, G7/G8/G9, branch value and ICLR-floor risks are unresolved with zero credit.
22. **Uncertainty disposition.** `CLOSE — RESTATES FULL OPEN PROBLEM`.
