# ONEBIT-K0 transcript-information route

## Route status

`NOT STARTED — GLOBAL UPPER BOUND PRECLUDES THE TARGET CONCLUSION`

The authorized route was

`YAO/MINIMAX -> TRANSCRIPT INFORMATION -> LOCALIZATION–REFINEMENT–TAIL COUPLING`.

It was not legal to start this route after the pre-protocol direct-resolution gate fired. No hard prior, deterministic design, KL/Hellinger/chi-square/TV calculation, Fano/Assouad/Le Cam reduction, or information inequality was proposed.

## Exact obstruction

Suppose, for contradiction, that the planned route proved an order-wise super-adaptive lower bound for an admissible family `P_{R,eta}` against every fully non-adaptive arbitrary measurable randomized protocol. Miao Theorem 2.1 supplies one such legal protocol on the larger class `D(2,R,1)` at the adaptive order. Restricting it to `P_{R,eta}` contradicts the proposed lower bound.

Therefore at least one premise in any such proof would have to fail. The likely failure modes listed by the PI are exactly the relevant ones:

- treating an arbitrary incidence row as spatially local;
- disallowing simultaneous bit extraction across cells;
- failing to reuse refinement bits after decoder-side localization;
- conditioning the prior on the deterministic design or protocol seed;
- using an interval-query counting lemma for arbitrary sets;
- restricting the decoder or public randomness;
- over-bounding Bernoulli KL near `0` or `1`;
- producing only the already-known matching adaptive lower bound.

## Relation to existing lower bounds

Lau–Scarlett Theorem 9 already proves the adaptive-order lower bound for arbitrary one-bit protocols. Theorem 11 obtains a stronger non-adaptive conclusion only because an interval can be informative for few spatial cells. Miao's periodic/coloring queries demonstrate why that combinatorial restriction does not survive the arbitrary-measurable model.

## Certificate class

No structural information lemma and no lower-bound signal were produced. The route is closed by external direct resolution, not by an unsuccessful proof search.
