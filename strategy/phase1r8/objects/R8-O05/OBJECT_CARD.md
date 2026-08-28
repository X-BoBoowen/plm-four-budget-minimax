# Native Object Card — R8-O05

1. **Object ID.** `R8-O05`.
2. **Source-supported ML problem.** Allocate a single finite experimental budget between which causal intervention targets to query and how many samples to collect from each, while learning a causal graph from finite observational and interventional data.
3. **Verified phenomenon/decision.** D03-S01 derives per-target interventional sample requirements but starts from an infinite observational oracle and a separating system; D03-S05 characterizes adaptive-round/intervention-count trade-offs under effectively perfect intervention information.
4. **Source and exact locus.** `R8-D03-S01`, pp.1–2 and Theorem 3/Corollary 4 plus Appendix B; `R8-D03-S05`, pp.1–2 problem setup and main matching adaptivity statements; D03-S04 supplies the current marginal-distance/causal-order comparison.
5. **Why ICLR should care.** Real interventions are costly in both target changes and repeated samples; treating an intervention as an unlimited oracle hides the central experimental-design budget.
6. **Native learner/system.** An adaptive causal-discovery procedure interacting with an unknown causal system through a declared finite intervention menu.
7. **Inputs.** Finite observational sample; initial essential graph or its declared estimate; finite intervention action/target menu; total sample/cost budget; interventional samples returned after each action; confidence parameters.
8. **Outputs/actions.** Sequentially select intervention target and requested sample count/batch; finally output a DAG, equivalence refinement or declared causal query answer.
9. **Feedback.** After each chosen target/batch, the system returns only the requested interventional samples and declared target metadata; the learner updates before the next action.
10. **Unavailable information.** True DAG, exact observational/interventional distributions, divergence parameters, unqueried interventions, future samples and unrestricted intervention oracle.
11. **Target risk/utility.** Probability of incorrect graph/query identification or total sample/intervention cost required for a declared confidence level.
12. **Randomness.** Observational/interventional samples, learner randomization, prior if Bayesian, and stochastic intervention outcomes where declared.
13. **Interaction order.** Receive finite observational data/menu/budget; for rounds `r=1,...,R`, choose target and batch based on prior transcript, receive samples, update; stop by the total budget; output and evaluate identification error.
14. **Dimensions/types.** `n` graph nodes, finite action menu, finite sample budget `B`, at most `R` adaptive rounds; samples may be continuous/discrete according to the declared SCM; output DAG lies in a finite combinatorial class.
15. **Asymptotic axes.** `n,B,R`, intervention size, confidence and separation/divergence may scale; access remains finite data from the declared menu.
16. **Compute/oracle model.** Polynomial operations on samples/graphs and any explicitly declared DAG-sampling routine; no infinite observational, perfect-orientation, exact-divergence or causal-planning oracle.
17. **Assumptions.** Causal Markov/faithfulness or source-declared identifiable SCM class, valid declared interventions, and a finite menu. Separations needed for finite-sample identification must be explicit. Assuming the true essential graph is known would materially simplify the native finite-observation setting and is not silently allowed.
18. **Historical eight-axis map.** ML problem: finite-budget adaptive causal discovery; input: finite observations plus queried interventions; unavailable: graph/distributions/unqueried data; target: identification error/sample cost; object: adaptive target-and-replication allocation; exact uncertainty: `not yet extracted`; falsifier: finite SCM/menu transcript; closest community: active causal discovery, best-arm/sample allocation and experimental design. It differs from performative prediction `HX-029` in interaction, target and causal-system semantics.
19. **Closest-theorem field map.** D03-S01 gives finite samples for a fixed separating system but assumes infinite observational access; D03-S05 gives matching adaptivity/intervention counts but not finite sampling noise. Their quantifiers/conclusions do not jointly allocate both resources.
20. **Direct-collision result.** No direct joint-budget theorem was certified by the frozen field screen. This non-hit gives no novelty or importance credit.
21. **Potential source-native falsifier exists?** `YES` — finite identifiable SCMs and the same intervention menu can test whether target/replication allocation is necessary; this is native to D03-S01/S05. No SCM is constructed.
22. **Earliest fatal gate.** `NONE FOUND IN PASS 2`.
23. **Evidence confidence.** Interfaces/source theorem boundaries: `HIGH`; exact finite-observation assumptions: `MEDIUM`; direct-collision completeness and computational feasibility: `LOW`.
24. **Object disposition.** `OBJECT-VALID — FREEZE FOR PASS 3`.
