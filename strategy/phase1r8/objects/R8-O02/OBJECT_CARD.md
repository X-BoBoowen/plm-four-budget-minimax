# Native Object Card — R8-O02

1. **Object ID.** `R8-O02`.
2. **Source-supported ML problem.** Debias uniform-objective federated training when each honest client can have a different enforced cooldown/minimum-separation rule and the availability distribution is unknown.
3. **Verified phenomenon/decision.** D01-S03 proves that common minimum separation induces a stationary participation distribution, that its imbalance biases FedAvg, and that count-based inverse-frequency corrections remove this bias. It explicitly states that its structural comparison theorem becomes nontrivial when clients have different separation parameters.
4. **Source and exact locus.** `R8-D01-S03`, p.5 Theorems 1–2, pp.6–8 Algorithm 1/Lemma 2/Theorem 3, and p.8 lines 682–686 on heterogeneous `R_i`; `R8-D01-S01`, Assumption 1 and Theorem 1 for the fixed-activation comparison.
5. **Why ICLR should care.** Device-specific privacy, charging, and scheduling rules create heterogeneous availability constraints; a uniform client objective should not silently become a device-frequency-weighted objective.
6. **Native learner/system.** Central server plus honest clients with client-specific system cooldown rules and local training.
7. **Inputs.** Client identities; current model; realized participant sets; returned local messages; declared client-specific cooldown parameters if imposed by the system; running count/scalar state.
8. **Outputs/actions.** Roundwise aggregation weights/model state and final model parameter.
9. **Feedback.** The server observes only which eligible clients actually participate and their returned messages after each broadcast; it may update counts after the observation.
10. **Unavailable information.** True client availability probabilities, future schedules, local raw data, absent-client updates, stationary distribution, and optimal model.
11. **Target risk/utility.** Optimization error or stationarity of the declared uniform/client-weighted global objective, not the endogenous participation-weighted objective.
12. **Randomness.** Local stochastic gradients and the source-style availability/scheduling chain with client-specific cooldowns.
13. **Interaction order.** System cooldown state and past history determine eligibility; availability realizes participating clients; participating clients compute/return; server updates counts, correction weights and model; repeat for `T` rounds.
14. **Dimensions/types.** `N,T,d` finite; `R_i` finite nonnegative integers; participant sets finite; parameters/messages real vectors; cooldown state is finite when all `R_i` are bounded.
15. **Asymptotic axes.** `T,N,d,max_i R_i`, heterogeneity and mixing parameters may scale; the native message interface and objective weights remain fixed.
16. **Compute/oracle model.** Polynomial-time vector/scalar updates using observed identities/messages and declared cooldown metadata. No stationary-distribution, transition-matrix, future-schedule or absent-gradient oracle.
17. **Assumptions.** Honest participation; source-style smooth losses; a finite, irreducible/aperiodic cooldown-augmented process with positive stationary mass for every target client. The Markov and positivity assumptions are source-aligned but may be unrealistic for permanently absent clients.
18. **Historical eight-axis map.** ML problem: heterogeneous honest cooldown FL; input: realized identities/messages/cooldown metadata; unavailable: stationary weights and absent data; target: uniform objective; object: cooldown-augmented participation chain coupled to optimization; exact uncertainty: `not yet extracted`; falsifier: finite honest heterogeneous-cooldown chain; closest community: Markov-chain FL and decentralized push–pull optimization. It is not `HX-030` Byzantine aggregation and not the optimizer-state precision object `HX-038`.
19. **Closest-theorem field map.** D01-S03 uses the same feedback and target but a common separation parameter in the stated structural theorem; its algorithmic rate uses irreducible/aperiodic Markov mixing. D01-S01 uses fixed activation events and different push–pull state. The residual is heterogeneous cooldown dynamics, not “correlated participation” generally.
20. **Direct-collision result.** The common-`R` count correction is occupied. No same-object theorem for the declared heterogeneous-cooldown augmented chain was certified in the frozen screen; zero novelty credit.
21. **Potential source-native falsifier exists?** `YES` — a finite heterogeneous-cooldown Markov-chain type can audit whether count correction targets the declared uniform objective; this type is the direct source extension noted at D01-S03 p.8. No chain is constructed here.
22. **Earliest fatal gate.** `NONE FOUND IN PASS 2`.
23. **Evidence confidence.** Native interface/common-`R` phenomenon: `HIGH`; heterogeneous residual and dimensions: `MEDIUM`; assumption realism: `MEDIUM`; collision completeness: `LOW`.
24. **Object disposition.** `OBJECT-VALID — FREEZE FOR PASS 3`.
