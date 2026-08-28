# Research-Uncertainty Card — R8-U07

1. **Uncertainty ID.** `R8-U07`.
2. **Parent ID and SHA-256.** `R8-O07`; `064F75564E5136115572AB1549B1CAB872C8C2CAE6D637206562E6FCFF908726`.
3. **One-sentence exact uncertainty.** For a fixed checkpoint with `p` quantized parameters from a finite alphabet `A`, bounded squared output discrepancy in `[0,1]`, and any calibration-dependent quantizer returning one element of `A^p`, is population discrepancy at most empirical calibration discrepancy plus `sqrt((p log|A|+log(2/delta))/(2m))` with probability at least `1-delta` over `m` i.i.d. calibration inputs?
4. **Inherited inputs and target.** Inputs: “Full-precision weights/architecture; finite unlabeled calibration inputs; allowed finite quantization alphabet/family; declared layerwise objective and computational budget.” Target: “Expected function discrepancy or declared prediction-loss increase between full-precision and quantized predictors on a future draw from the stated deployment distribution.”
5. **Exact quantifiers.** `forall` fixed checkpoints, distributions, finite alphabets, parameter counts, calibration-dependent output rules and `delta in (0,1)` under the bounded-loss assumption; probability is over the i.i.d. calibration sample.
6. **Assumptions.** Inherits identical calibration/deployment distribution, fixed checkpoint and finite alphabet; adds bounded squared discrepancy scaled to `[0,1]`.
7. **Independent truth/falsity test.** The displayed finite-class generalization inequality has a definite truth value independent of whether it is useful.
8. **Why this is not the full paper.** It excludes sharper data-dependent complexity, multilayer proxy-to-loss relations, unbounded outputs, shift and practical bit allocation.
9. **Dependency position.** It is a generic calibration-to-population step after the quantizer returns a finite-class hypothesis.
10. **Future decision if true.** Truth would provide only a generic finite-class bound, leaving the meaningful proxy and scale dependence unresolved.
11. **Mechanism that dies if false.** This exact finite-class constant would die; calibration generalization generally would not.
12. **Closest primary theorem.** D04-S01 Theorem 3.1 for calibration/data-matrix error under random inputs.
13. **Residual difference.** Same calibration/checkpoint access; arbitrary finite output class and future-draw expected discrepancy rather than single-layer matrix error.
14. **Standardness risk.** Fatal: Hoeffding’s inequality plus a union bound over at most `|A|^p` outputs mechanically gives the stated form, including data-dependent selection.
15. **Native falsifier class.** A fixed checkpoint, finite alphabet and i.i.d. calibration/deployment distribution.
16. **Possible probe type.** `CENTRAL-LEMMA PROBE` in form, but the proposition is routine.
17. **Why other types are inappropriate.** It is neither representative of the proxy-to-deployment mechanism nor an access counterexample.
18. **Expected proof obligation.** Apply uniform finite-class concentration to the discrepancy class induced by quantized checkpoints.
19. **Cap concept.** One union-bound derivation settles the statement; that mechanical route triggers the standardness closure.
20. **Forbidden extrapolations.** No claim of a useful dimension dependence, proxy validity, distribution shift, novelty, paper floor, Idea status or ICLR value.
21. **Pre-signal soft flags.** Useful complexity, multilayer lift, G7/G8/G9 and paper floor remain zero-credit and cannot rescue routine mathematics.
22. **Uncertainty disposition.** `CLOSE — STANDARD/ROUTINE`.
