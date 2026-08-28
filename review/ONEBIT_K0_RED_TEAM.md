> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# ONEBIT-K0 hostile Reviewer-2 audit

## Review target

Whether Miao arXiv:2607.24358v1 is direct enough to trigger the PI's pre-protocol terminal gate for the normalized Lau–Scarlett problem.

## Attacks and findings

### 1. “It is only a preprint.”

Correct. It is not peer reviewed, and this project must not claim final community acceptance. The terminal gate asks whether a direct resolution is found. A public theorem with an explicit same-model construction qualifies; the decision is appropriately source-based and zero-credit.

### 2. “The queries may secretly depend on the decoded center.”

The encoder sets are functions only of public seeds drawn before communication. The center appears in decoder-side subtractions, phase selection, gates, and weights. Appendix D gives fixed Borel-set formulas and a sigma-field separation. This attack does not expose theorem drift.

### 3. “Public coins are weaker or different from the allowed randomness.”

They are a legal subclass. A single public-coin upper bound defeats a universal lower bound over all permitted public/private randomized protocols.

### 4. “The construction covers only parametric or smooth distributions.”

False. Theorem 2.1 is uniform over the full central-moment class and explicitly allows discrete, asymmetric, and unbounded-support laws.

### 5. “The Borel sets are thresholds or intervals in disguise.”

False. They are nonlocal periodic unions or random cell-coloring unions. This is why the result coexists with Lau–Scarlett's threshold/interval lower bound.

### 6. “The result is two-stage because decoding happens in stages.”

The messages may be decoded sequentially, but every query is compiled before any message and acquisition can be parallel. Decoder adaptivity is not query adaptivity under the source definition.

### 7. “The theorem does not cover `delta=1/3`.”

It covers every `0<delta<1/2`; `1/3` is included. The separate matching lower-bound corollary uses a possibly smaller high-confidence range, but K0 is killed by the upper bound alone.

### 8. “The theorem assumes small epsilon.”

It assumes `epsilon<=c_k sigma`, which is exactly the asymptotic small-error regime where an order-wise extra factor could appear. Constant-error complements cannot sustain a divergent separation from the stated benchmark.

### 9. “The proof may have a latent conditioning error.”

This is the most serious residual risk. The refinement samples and seeds are disjoint from the localization block, and Lemma 2.3 explicitly restores their product law conditional on the decoded center. The subsequent second-moment bounds are uniform over successful centers. No specific contradiction was found in the full proof audit, but peer-review uncertainty remains.

### 10. “A rare-tail family might still be harder than the full class.”

Impossible under the same loss and protocol class: minimax difficulty is monotone under set inclusion in the opposite direction. A full-class upper bound restricts to every subfamily.

### 11. “An older SDPI/communication theorem proves interaction necessity anyway.”

The cited older results use parametric geometry, high-dimensional structure, privacy, or task-specific channel restrictions. None invalidates this explicit native-model protocol.

### 12. “The project should continue the negative route to independently refute the preprint.”

Not under the present authorization. The source-stage stop gate is mandatory. A formal independent proof audit of Miao v1 would be a new, separately authorized task, not a continuation of ONEBIT-K0.

## Reviewer-2 verdict

The direct-resolution gate is satisfied. Continuing the proposed rare-tail negative kernel would be theorem-inconsistent unless the project first produced a concrete flaw in the public upper bound under separate authorization.

`ACCEPT TERMINAL CLOSE; ZERO PROJECT SCIENTIFIC CREDIT`
