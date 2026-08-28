# G07 Pairwise Distinctness Audit

**Universe audited:** the seven generated programs before applying generation kills.  
**Decision rule:** different proof techniques do not create different ideas; the mathematical object, possible conclusion and paper-level contribution must differ. A killed idea remains in the audit so that portfolio size is not retroactively inflated.

## Mechanism map

| Idea | Primary mathematical object | Information learned if successful |
|---|---|---|
| G07-I01 | one-sided optimal Bellman certificate | global optimality cancels first-order IBE and enables a linear exact-setting upper |
| G07-I02 | paired hidden-sign, mean-cancelled hard family | feature-mean coverage can conceal statewise optimal decisions, forcing a square-root exact-setting lower |
| G07-I03 | optimal action-gap tail / margin exponent | decision-boundary mass controls a continuum of IBE exponents |
| G07-I04 | tangent cone and order of contact of the optimal feature-occupancy face with the data subspace | occupancy transversality, not merely the covered mean, determines first- versus second-order sensitivity |
| G07-I05 | optimal-policy disagreement in a compatible-model version space | robust decision ambiguity would characterize learnability; killed because this collides with Ordec and becomes circular |
| G07-I06 | comparator optimality slack `Delta` interacting multiplicatively with IBE | near-optimality could cause a nonadditive exponent transition |
| G07-I07 | runtime reduction between exhaustive and polynomial-time learners | exponent could be computational rather than statistical; killed for lack of a baseline-preserving hardness basis |

## All pairwise comparisons

| Idea A | Idea B | Different conclusion? | Different mathematical object? | Different contribution if successful? | Duplicate? |
|---|---|---|---|---|---|
| I01 | I02 | Yes: constructive linear upper vs information-theoretic square-root lower. | Yes: certificate/saddle object vs hidden-sign family. | Yes: algorithmic optimality principle vs impossibility of aggregate coverage. | No. They are opposing answers, but not “prove A / fail to prove A”: each requires an independent reusable object and paper story. |
| I01 | I03 | Yes: unconditional exact upper vs conditional exponent curve. | Yes: one-sided certificate vs margin-tail distribution. | Yes: resolves exact fork vs stratifies decision stability. | No. |
| I01 | I04 | Yes: unconditional exact upper vs geometric conditional dichotomy. | Yes: Bellman certificate vs occupancy tangent cone. | Yes: algorithmic theorem vs sensitivity characterization. | No, unless the eventual certificate is merely a restatement of positive transversality; that would require merging. |
| I01 | I05 | Yes: exact upper vs version-space characterization. | Yes initially: certificate vs disagreement game. | Potentially, but I05's contribution is already occupied by Ordec. | No internal duplicate; I05 is killed by external collision. |
| I01 | I06 | Yes: `Delta=0` exact endpoint vs a two-parameter interpolation law. | Yes: optimal certificate vs slack-sensitive ambiguity product. | Yes if I06 has matching intermediate lower regimes; otherwise I06 becomes a corollary of I01 and must be killed. | No at generation, conditional on nontrivial interpolation. |
| I01 | I07 | Yes: statistical/efficient upper vs runtime separation. | Yes: certificate vs reduction. | Yes: learnability theorem vs complexity boundary. | No; I07 is killed for lack of foundation. |
| I02 | I03 | Yes: worst-case exact lower vs margin-indexed matching rates. | Yes: cancellation packing vs gap-tail distribution. | Yes: impossibility of mean coverage vs decision-stability phase diagram. | No. |
| I02 | I04 | Yes: one exact hard family vs a necessary/sufficient geometric boundary. | Yes: hidden signs vs tangent order. | Yes: lower endpoint vs unifying geometry. | No, provided I04 proves a general dichotomy rather than simply naming I02's cancellation. |
| I02 | I05 | Yes: concrete exact lower vs version-space characterization. | Yes: gadget vs ambiguity coefficient. | Yes in principle. | No internal duplicate; I05 is externally collided. |
| I02 | I06 | Yes: optimal-comparator square-root worst case vs rate as comparator slack varies. | Yes: mean cancellation vs two-scale slack family. | Yes: exact impossibility vs interpolation/discontinuity law. | No; if I06 lower uses only a relabeled I02 family at `Delta=0`, it fails. |
| I02 | I07 | Yes: information-theoretic lower vs polynomial-time-only lower with an information-theoretic upper. | Yes: indistinguishability vs complexity reduction. | Yes: statistical impossibility vs computational barrier. | No; I07 is killed. |
| I03 | I04 | Yes: exponent indexed by decision-margin mass vs first/second-order occupancy sensitivity. | Yes: action-gap distribution vs optimal-face tangent cone/data angle. | Yes: classification-style stability vs convex-geometric observability. | No. Neither parameter is a monotone reparameterization of the other: identical gap tails can have different data-null tangent geometry and vice versa. |
| I03 | I05 | Yes: instance margin subclass vs compatible-model ambiguity. | Yes: within-model gaps vs across-model decision disagreement. | Yes in principle. | No; I05 is killed by Ordec/circularity. |
| I03 | I06 | Yes: statewise gap-tail exponent vs comparator-global slack exponent. | Yes: distribution of local gaps vs scalar comparator suboptimality coupled to IBE. | Yes: structural subclass rates vs expert-quality interpolation. | No. `Delta` does not determine the gap-tail law. |
| I03 | I07 | Yes: statistical structural rates vs runtime separation. | Yes: margin functional vs reduction. | Yes. | No; I07 is killed. |
| I04 | I05 | Yes: local occupancy-body sensitivity vs ambiguity among statistically compatible models. | Yes: tangent/normal cones vs robust model-policy game. | Yes in principle: optimization geometry vs information geometry. | No; I05 is killed externally. |
| I04 | I06 | Yes: transversality dichotomy vs optimality-slack interpolation. | Yes: local occupancy angle/order vs scalar `Delta` interaction. | Yes: observability boundary vs near-expert phase transition. | No. |
| I04 | I07 | Yes: information-theoretic geometric boundary vs runtime boundary. | Yes: occupancy cone vs hardness reduction. | Yes. | No; I07 is killed. |
| I05 | I06 | Yes: version-space decision ambiguity vs comparator-slack rate. | Yes. | Yes in principle. | No internal duplicate; I05 is killed. |
| I05 | I07 | Yes: statistical characterization vs computational separation. | Yes: decision coefficient vs reduction. | Yes. | No; both are killed for different reasons. |
| I06 | I07 | Yes: two-parameter minimax statistical law vs runtime gap. | Yes: slack-sensitive certificate/family vs computational reduction. | Yes. | No; I07 is killed. |

## Three-characterization audit

The three generated characterization mechanisms were deliberately different:

1. **G07-I03 — decision margin:** controlled by how much optimal occupancy lies near action-indifference boundaries. It distinguishes uniform-gap/low-noise regimes from abundant-near-tie regimes. It is defined from `Q*` action gaps, not learned error, and would explain a continuum of exponents.
2. **G07-I04 — optimal-occupancy transversality:** controlled by the order of contact between a feasible occupancy body, its optimal exposed face and the data-nullspace. It distinguishes transversally identified optima from tangential cancellation regimes. It is an optimization-geometric property, not final regret, and would explain why aggregate coverage sometimes retains first-order control information.
3. **G07-I05 — version-space information geometry:** controlled by disagreement among optimal decisions of statistically compatible models. It would distinguish robustly decidable from ambiguous model classes. It is conceptually different from both margins and occupancy tangency, but its useful value-weighted form is already captured by Ordec; therefore it was killed rather than retained as a renamed third characterization.

Thus the generation process satisfied the mechanism-diversity requirement, but the surviving portfolio contains only two characterization programs because 7 was not treated as a survival quota.

## Exact-upper versus exact-lower audit

G07-I01 and G07-I02 are not duplicate positive/negative phrasings:

- I01 needs a searchable **one-sided optimality certificate**, a robust algorithm, a replacement for smoothing, adaptive-tuple concentration and polynomial-time implementation. Its ICLR story is that optimal control admits first-order robustness even when arbitrary policy competition does not.
- I02 needs a **mean-cancelled optimality gadget**, uniform IBE verification, hidden-sign indistinguishability, constant feature-mean coverage and a minimax reduction. Its ICLR story is that aggregate feature coverage fundamentally fails to identify optimal local decisions.

Even though the two candidate theorems cannot both be true as stated, they demand different objects, obstacles and contributions and therefore remain legitimate Tournament answer branches.

## Distinctness disposition

- No pair of surviving ideas is merged at generation.
- G07-I05 is not retained: external collision plus circularity is stronger than any internal distinctness claim.
- G07-I07 is not retained: an explicit complexity model without a baseline-preserving reduction is not a research program that clears the generation gate.
- Final unranked Tournament input set: **I01, I02, I03, I04, I06**.
