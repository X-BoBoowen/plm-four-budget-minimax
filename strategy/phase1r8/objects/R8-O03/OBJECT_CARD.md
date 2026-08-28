# Native Object Card — R8-O03

1. **Object ID.** `R8-O03`.
2. **Source-supported ML problem.** Under a fixed total bit budget, select bit depth and the resulting number of quantized synthetic examples for a declared condensation/training procedure.
3. **Verified phenomenon/decision.** D02-S01 states `m(b)=floor(M/(bd))` and a high-probability risk upper bound with a decreasing sample term and increasing quantization terms as bit depth changes.
4. **Source and exact locus.** `R8-D02-S01`, p.5 Algorithm 1/Assumptions 4.1–4.4, Theorem 4.5 and Table 1; Appendix B proof.
5. **Why ICLR should care.** Synthetic training data are stored/transmitted under memory constraints, so precision and sample count are operational decisions.
6. **Native learner/system.** Declared bilevel condensation routine followed by the declared downstream trainer.
7. **Inputs.** Finite labeled dataset, total memory `M`, dimension `d`, allowed finite bit depths, quantizer family, training/validation losses and downstream trainer.
8. **Outputs/actions.** Bit depth `b`, quantized synthetic set of size `m(b)`, and the downstream model trained on it.
9. **Feedback.** Inner training and outer validation gradients during condensation; no test feedback.
10. **Unavailable information.** Population distribution, future labels, arbitrary future trainers and oracle deployment risk.
11. **Target risk/utility.** Population loss of the declared downstream hypothesis subject to the bit budget.
12. **Randomness.** Training sample, optimization randomness, quantizer randomness if declared, and downstream initialization.
13. **Interaction order.** Observe training data and budget; select/optimize the quantized condensed set and bit depth; train the declared learner; evaluate on the population only after the decision.
14. **Dimensions/types.** `M,b,d,m` finite integers; synthetic examples in the source data domain; model parameters real-valued; allowed `b` is a finite set.
15. **Asymptotic axes.** `M,d`, sample size and hypothesis complexity may scale; the declared learner/quantizer family is fixed.
16. **Compute/oracle model.** Declared bilevel gradients and finite enumeration of allowed bit depths; no population-risk oracle.
17. **Assumptions.** Source Lipschitzness, smoothness, quantizer error and Rademacher-complexity bounds; these are strong and do not make population risk observable.
18. **Historical eight-axis map.** ML problem: one-shot bit-budgeted condensation; input: dataset/budget/trainer; unavailable: population and future trainers; target: declared downstream risk; object: scalar bit/sample allocation plus synthetic training map; exact uncertainty: `not yet extracted`; falsifier: declared learner/dataset; closest community: dataset condensation, coresets and quantization generalization. It is distinct from recursive synthetic collapse `HX-014` but shares allocation syntax with `HX-020` only superficially.
19. **Closest-theorem field map.** D02-S01 Theorem 4.5 has the same inputs/access/assumptions and supplies the displayed high-probability upper bound; its allowed `b` values form a finite decision set.
20. **Direct-collision result.** The source directly supplies the advertised trade-off bound. Choosing the best `b` for that displayed bound is finite scalar optimization, not an unoccupied object.
21. **Potential source-native falsifier exists?** `YES` — a declared dataset/trainer/bit-budget comparison type exists, but this cannot cure the standardness failure.
22. **Earliest fatal gate.** Gate 9: the residual decision is a routine finite minimization of an existing bound; its possible local conclusions are mechanically determined.
23. **Evidence confidence.** Interface/locus/direct bound: `HIGH`; theorem validity beyond the frozen source audit: `UNASSESSED`; closure gate: `HIGH`.
24. **Object disposition.** `CLOSE — STANDARD MATHEMATICS`.
