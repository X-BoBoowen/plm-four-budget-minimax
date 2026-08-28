# Research-Uncertainty Card — R8-U05

1. **Uncertainty ID.** `R8-U05`.
2. **Parent ID and SHA-256.** `R8-O05`; `ABA6AA2C9610F8CBDF09E068F317195D4D33D34D572603C35D55D53A4B212B24`.
3. **One-sentence exact uncertainty.** Within the three-node chain/fork Markov-equivalence class with a finite menu of single-node perfect interventions and linear-Gaussian mechanisms, does there exist a total sample budget `B` for which every policy minimizing the number of distinct intervention targets has strictly larger worst-case graph-recovery error than some policy allocating repeated samples to a different target set?
4. **Inherited inputs and target.** Inputs: “Finite observational sample; initial essential graph or its declared estimate; finite intervention action/target menu; total sample/cost budget; interventional samples returned after each action; confidence parameters.” Target: “Probability of incorrect graph/query identification or total sample/intervention cost required for a declared confidence level.”
5. **Exact quantifiers.** `exists` one three-node linear-Gaussian instance family and finite `B`; `forall` target-count-minimizing policies under the declared menu; `exists` one alternative finite-sample allocation with strictly smaller worst-case recovery error.
6. **Assumptions.** Inherits finite observations/interventions; locally fixes three observed nodes, linear-Gaussian causally sufficient SCMs, perfect single-node interventions and a finite budget.
7. **Independent truth/falsity test.** The finite comparison has a definite truth value under the declared risks and policies and does not reference a future theorem.
8. **Why this is not the full paper.** It is one fixed-size separation example; it excludes scaling, optimal algorithms, general graphs and any rate characterization.
9. **Dependency position.** It tests whether intervention-count and sample-count objectives can disagree in the smallest native setting.
10. **Future decision if true.** Truth would justify distinguishing the two resources but would not choose or certify a general allocation law.
11. **Mechanism that dies if false.** Only this three-node witness route would die; joint-budget importance could persist on larger graphs.
12. **Closest primary theorem.** D03-S01 Theorem 3/Corollary 4 for finite repeated samples and D03-S05 main adaptivity result for intervention counts.
13. **Residual difference.** Same causal menu target; one finite risk comparison combining resources rather than either source’s separate count.
14. **Standardness risk.** The finite Gaussian risk calculation may be routine once parameters are fixed; more importantly, either outcome concerns one microcase only.
15. **Native falsifier class.** The same three-node chain/fork menu and finite Gaussian samples.
16. **Possible probe type.** `CENTRAL-LEMMA PROBE` in form.
17. **Why other types are inappropriate.** One three-node case is not full-theorem representative and does not challenge the declared access.
18. **Expected proof obligation.** Compare the finite-sample testing risks of the two allocation classes in the declared three-node family.
19. **Cap concept.** Finite policy-class and Gaussian-risk certificates could settle the microcase without a full theorem.
20. **Forbidden extrapolations.** No claim about general graphs, asymptotic allocation, novelty, algorithmic optimality, paper floor or Idea eligibility.
21. **Pre-signal soft flags.** Representativeness is unresolved; G7/G8/G9, lift, efficiency and ICLR floor receive zero credit.
22. **Uncertainty disposition.** `CLOSE — NOT CENTRAL`.
