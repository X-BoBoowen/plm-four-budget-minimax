# Native Object Card — R8-O06

1. **Object ID.** `R8-O06`.
2. **Source-supported ML problem.** Discover or verify a causal graph when attempted interventions have unknown off-target behavior and the learner observes outcome samples but may not be told the exact subset actually intervened upon.
3. **Verified phenomenon/decision.** D03-S03 models stochastic off-target actions and proves verification/search results when action distributions (or edge-cut probabilities) are known and realized intervention targets are observed; it states these as key assumptions.
4. **Source and exact locus.** `R8-D03-S03`, pp.1–2 action model/assumptions, pp.3–4 Problems 5 and Theorems 6–8, p.4 cut-probability access; D03-S01 supplies finite-sample causal graph feedback.
5. **Why ICLR should care.** Biological and behavioral interventions can miss or affect unintended variables; assuming exact target realization metadata can remove the learning problem created by the experiment itself.
6. **Native learner/system.** An adaptive experimenter/causal learner choosing from a finite attempted-action menu and receiving interventional outcome samples.
7. **Inputs.** Observational data or initial essential graph estimate; attempted action labels; finite outcome samples after each action; declared intervention-cost budget; any target metadata explicitly returned by the instrument.
8. **Outputs/actions.** Choose attempted interventions and stopping time; output verification decision, recovered DAG or equivalence refinement.
9. **Feedback.** For each attempted action, the causal system stochastically realizes an unobserved/partially observed intervention subset and returns outcome samples; the learner sees only the declared instrument metadata and outcomes before choosing again.
10. **Unavailable information.** True DAG, off-target action distributions/cut probabilities, unqueried interventional laws, and—under the strict native variant—the exact realized target subset.
11. **Target risk/utility.** Graph-verification/recovery error and total expected intervention/sample cost under the same attempted-action interface.
12. **Randomness.** Off-target action realization, outcome sampling, learner randomization and observational sampling.
13. **Interaction order.** Learner observes current transcript and selects attempted action; system draws the actual intervention subset from its unknown action law; samples outcomes; returns only allowed feedback; learner updates/stops; target evaluated against the latent true graph.
14. **Dimensions/types.** Finite node set `V`, DAG class, finite action menu `k`, intervention subsets in `2^V`, finite samples per attempt and finite budget; outcome domains source-declared continuous/discrete.
15. **Asymptotic axes.** `|V|,k`, intervention/sample budget, action-law separation and confidence may scale; feedback content is fixed and cannot expand to realized-target labels post hoc.
16. **Compute/oracle model.** Polynomial-time processing of observed samples/actions and declared causal tests; no cut-probability, realized-target, true-DAG, unrestricted-intervention or exact-distribution oracle.
17. **Assumptions.** A declared SCM/intervention family in which outcome changes can in principle contain information about targets/edges; causal sufficiency/faithfulness and separation must be explicit. These assumptions may fail biologically and cannot be added after an access failure.
18. **Historical eight-axis map.** ML problem: causal discovery through noisy attempted interventions; input: attempted labels/outcomes; unavailable: true realized targets/action laws/DAG; target: graph identification and cost; object: latent action channel composed with causal experiment; exact uncertainty: `not yet extracted`; falsifier: two source-native action-law/SCM transcript types; closest community: off-target causal discovery, latent interventions and experiment design. It is not performative prediction `HX-029` and uses no compatible-world offline-RL selector.
19. **Closest-theorem field map.** D03-S03 has the same attempted actions/target but assumes known cut probabilities and observed realized subsets; D03-S01 has finite outcome samples but perfect declared targets and an observational oracle. The access difference is exact and potentially fatal, not a novelty claim.
20. **Direct-collision result.** Known-action-law/observed-target verification and search are directly occupied. No primary theorem for the frozen unknown-law/unobserved-realization access was certified in Pass 1.
21. **Potential source-native falsifier exists?** `YES` — an observationally equivalent attempted-action transcript pair with different target graphs is the native access/falsifier type implied by the removed D03-S03 assumptions; no pair is constructed.
22. **Earliest fatal gate.** `NONE FOUND IN PASS 2`; identifiability is unresolved, not assumed.
23. **Evidence confidence.** Source assumptions/interface gap: `HIGH`; existence of an appropriate finite native falsifier class: `MEDIUM`; identifiability and collision status: `LOW`.
24. **Object disposition.** `OBJECT-VALID — FREEZE FOR PASS 3`.
