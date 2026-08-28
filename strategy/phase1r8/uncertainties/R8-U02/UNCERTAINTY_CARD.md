# Research-Uncertainty Card — R8-U02

1. **Uncertainty ID.** `R8-U02`.
2. **Parent ID and SHA-256.** `R8-O02`; `28E573E1CFD258893689B64FAF10F20EAA63872BFA34D36A67763241A5CF4DCF`.
3. **One-sentence exact uncertainty.** For every finite irreducible aperiodic cooldown-augmented Markov chain induced by declared heterogeneous `R_i`, do empirical client frequencies satisfy `max_i E[(n_i(t)/t-pi_i)^2] <= 4 tau_mix/t` for all `t >= tau_mix`, where `pi_i` are stationary client marginals and `tau_mix` is the total-variation mixing time?
4. **Inherited inputs and target.** Inputs: “Client identities; current model; realized participant sets; returned local messages; declared client-specific cooldown parameters if imposed by the system; running count/scalar state.” Target: “Optimization error or stationarity of the declared uniform/client-weighted global objective, not the endogenous participation-weighted objective.”
5. **Exact quantifiers.** `forall` finite chain state spaces, client projections, heterogeneous cooldown vectors and `t >= tau_mix`; expectation is over the chain from the source-style initial state; the numerical constant is fixed at four.
6. **Assumptions.** Inherits honest participation and finite heterogeneous cooldown state; explicitly assumes irreducibility/aperiodicity and the standard total-variation mixing time.
7. **Independent truth/falsity test.** The displayed inequality can be proven or falsified for the stated finite chains without reference to any eventual FL rate.
8. **Why this is not the full paper.** It concerns only empirical-frequency estimation; it excludes inverse-weight stability, coupled optimization, heterogeneity, rates and the uniform-objective conclusion.
9. **Dependency position.** It lies upstream of using counts as debiasing weights, but is only one concentration component.
10. **Future decision if true.** A true inequality would leave inverse-ratio and optimization coupling as separate obligations.
11. **Mechanism that dies if false.** This fixed constant/mixing-time frequency certificate would die, not count-based debiasing generally.
12. **Closest primary theorem.** D01-S03 Lemma 2/Corollary 2, pp.7 and 28, which controls count-derived inverse weights for its common-separation chain.
13. **Residual difference.** Same realized-count access; heterogeneous cooldown chain and raw-frequency MSE; uniform finite-chain quantifier rather than the source’s particular construction.
14. **Standardness risk.** High: additive-functional variance/mixing bounds for finite Markov chains mechanically control empirical frequencies; changing constants does not alter the scientific mechanism.
15. **Native falsifier class.** A finite cooldown-augmented chain with its client-indicator additive function.
16. **Possible probe type.** `CENTRAL-LEMMA PROBE` in form, but it fails the standardness gate.
17. **Why other types are inappropriate.** It is not a full-theorem representative and does not test native access/identifiability.
18. **Expected proof obligation.** Apply a finite-chain additive-functional variance inequality to each client indicator.
19. **Cap concept.** One source-to-standard-theorem assumption map and constant audit would settle the displayed local inequality; that very mechanical cap certifies routine status.
20. **Forbidden extrapolations.** No inference to inverse frequencies, FL convergence, optimal rates, novelty, paper value or eligibility.
21. **Pre-signal soft flags.** G7/G8/G9, optimization lift, efficient implementation and ICLR floor remain zero-credit; they do not rescue standardness.
22. **Uncertainty disposition.** `CLOSE — STANDARD/ROUTINE`.
