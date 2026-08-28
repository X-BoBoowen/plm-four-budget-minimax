# Native Object Card — R8-O04

1. **Object ID.** `R8-O04`.
2. **Source-supported ML problem.** Construct one synthetic dataset with a declared ordering or nesting so that the same declared downstream training algorithm remains effective when a user deploys any registered prefix budget.
3. **Verified phenomenon/decision.** D02-S03 reports that subsets of a jointly distilled set can perform substantially worse than separately distilled sets of the same size and introduces a boosting mechanism to improve multiple-budget subsets.
4. **Source and exact locus.** `R8-D02-S03`, abstract/Introduction, bilevel objective and exact meta-gradient in Section 3, randomized truncated-BPTT method, and the empirical intercorrelation/subset sections; D02-S01 supplies a distinct population-risk/bit-budget comparison.
5. **Why ICLR should care.** Condensed datasets are deployed under changing storage or compute budgets; separately redistilling for every budget defeats one-shot reuse.
6. **Native learner/system.** A condensation algorithm and a fixed downstream training algorithm/hyperparameter class declared before condensation.
7. **Inputs.** Finite labeled training data; maximum synthetic budget `K`; declared ordering/nesting format; declared downstream training map including initialization law and step schedule; optional registered budget set `B subseteq {1,...,K}`.
8. **Outputs/actions.** An ordered synthetic sequence or nested weighted sets; at deployment, a registered budget `k` selects the first/nested `k` items and the declared trainer outputs a predictor.
9. **Feedback.** During condensation the algorithm observes training/validation losses and permitted differentiated training trajectories; after freezing the sequence, it receives no future-task or test feedback.
10. **Unavailable information.** Unknown future tasks, arbitrary downstream algorithms, future deployment labels, population risk oracle and per-budget redistillation after the output is frozen.
11. **Target risk/utility.** For each registered `k`, the empirical or declared population risk of the predictor trained from the `k`-prefix, compared only with the full-data output or separately condensed `k`-set under the same declared trainer.
12. **Randomness.** Training sample, condensation randomness, randomized truncation, downstream initialization/minibatches and registered deployment-budget draw if used.
13. **Interaction order.** Fix learner and budget set; observe full training data; output the complete ordered/nested synthetic object once; later reveal/select registered `k`; train only on the corresponding prefix; evaluate under the declared target.
14. **Dimensions/types.** Training set finite; `K` and every `k` finite; synthetic examples/labels lie in the allowed continuous data/label domains; model parameters are finite-dimensional; the budget set is finite.
15. **Asymptotic axes.** Original sample size, `K`, data/model dimension and training horizon may scale; the downstream trainer and registered budget family remain fixed.
16. **Compute/oracle model.** Declared differentiation through or unbiased estimation of the finite training trajectory is callable; population labels, arbitrary future trainers and per-budget oracle optima are not.
17. **Assumptions.** Exactly the declared one-shot bilevel training map, finite registered budgets and source-realistic differentiability where used. No universal-across-all-learners claim is allowed.
18. **Historical eight-axis map.** ML problem: reusable one-shot multi-budget condensation; input: dataset/trainer/budgets; unavailable: future tasks/trainers and test labels; target: same-trainer prefix performance; object: ordered/nested synthetic training set; exact uncertainty: `not yet extracted`; falsifier: same dataset/trainer with registered prefixes; closest community: dataset distillation and learning-algorithm-dependent compression. It differs from `HX-014` on recursion, target and feedback and does not reuse its tail-collapse mechanism.
19. **Closest-theorem field map.** D02-S01 has a bit/sample population upper bound for a quantized set but no ordered-prefix quantifier. D02-S03 supplies an algorithm and empirical subset behavior, not a universal theorem. The inaccessible theoretical-study source cannot support a field claim.
20. **Direct-collision result.** No direct same-object theorem was certified. D02-S03’s boosting method occupies an algorithmic instance and empirical claim; any later uncertainty must not relabel those results as unknown.
21. **Potential source-native falsifier exists?** `YES` — a finite dataset, fixed trainer and registered-prefix performance type directly matches the empirical source mechanism; no dataset or witness is constructed.
22. **Earliest fatal gate.** `NONE FOUND IN PASS 2`.
23. **Evidence confidence.** Native interface and empirical phenomenon: `HIGH`; population-target support: `MEDIUM`; theorem collision and standardness: `LOW`; full-paper obligations: unassessed.
24. **Object disposition.** `OBJECT-VALID — FREEZE FOR PASS 3`.
