# ONEBIT-K0 coding-falsifier record

## Status

`FAMILY-SPECIFIC FALSIFIER NOT STARTED — FULL-CLASS CODING RESOLUTION IS STRONGER`

The planned hostile falsifier was required to attack the same frozen family. Because the direct-resolution gate fired before any family was frozen, that experiment was never activated.

## Stronger external construction

Miao arXiv:2607.24358v1 provides two explicit one-batch constructions uniform over the full class.

### Dyadic construction

- **Queries fixed in advance:** deterministic codebook localization; public random phase/threshold base queries; public random scale, phase pair, and threshold correction queries.
- **Encoder sets:** periodic Borel sets, expressed in Appendix D as countable unions of half-open intervals.
- **Decoder:** first decodes a coarse center; then selects safe periodic phases and applies control-variate/importance weights to already stored refinement bits; no query changes.
- **Risk:** conditional median-of-means bounds plus localization give uniform `(epsilon,delta)` accuracy.
- **`k=2` scaling:** the correction second moment is `O(sigma^2 J)` with `J=O(ell(sigma/epsilon))`, yielding the adaptive-order refinement term.

### Continuous-scale construction

- Each query pre-samples a scale, shift, and pairwise-independent cell coloring.
- The encoder sends the color bit of the cell containing its sample.
- Decoder-side adjacent-cell gradients and a same-cell control variate reproduce displacement after a center is decoded.
- Moment-matched scale sampling gives the same three tail regimes.

Either construction applies to every member of any hypothetical frozen rare-tail family. This is stronger than a family-specific incidence code and supplies the exact asymptotic counterpoint that K0's falsifier would have sought.

## Scope

This record does not claim a new project result and does not relabel the terminal state as `FROZEN RARE-TAIL FAMILY FALSIFIED`, because no family was frozen. The applicable terminal is the earlier, stronger `DIRECT RESOLUTION FOUND — CLOSE`.
