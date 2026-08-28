# Frozen Load-Bearing Claim

Freeze time: `2026-08-10T17:20:23.1528157+08:00`  
Observation state: source/version audit, definition audit, public claim map, and dependency DAG observed; no finite falsifier or repair-route result file existed.

## Frozen version

Karchmer--Malach, ICML 2025/PMLR 267 proceedings PDF, SHA-256 `CB630F3E6A4A3D8DE57EAD6E1F9ED79E2B38B100D9DF1A5557D0E9C3B5F0B4F2`, Appendix A.2, the oracle-removal paragraph between Eqs. (6) and (7), on printed PDF p. 11 (file page 11/20).

Supporting frozen artifacts:

- `PUBLIC_CLAIM_MAP.md`: `73C9BB404256DB63D5D37F35231D5BD68EC3D8FA83FE1FC5FA31ADDAE1788D97`
- `PROOF_DEPENDENCY_DAG.md`: `ECDD9D31D0444D6363B45D6C3E7C99660BD7221C1C521FF1AD2631A193572CB9`

## FROZEN LOAD-BEARING CLAIM

Let `F subset {+1,-1}^X` be finite, `mu` a prior on `F`, and `rho` an example distribution. Draw `f,g` independently from `mu` and `x,z` independently from `rho`. The oracle-aided predictor is

`P_or(z)=g(z) g(x) f(x)`.

The public proof asserts that the factor `B=g(x)f(x)` can be sampled directly as a Bernoulli random variable, independently of `z,g,f`, using its marginal mean, thereby defining an oracle-free predictor

`P_dec(z)=g(z) B`

whose positive weak-prediction guarantee against `f(z)` is the one used in Eq. (7). Thus the frozen mathematical claim is the preservation implication

`E[P_or(z)f(z)] >= gamma > 0  ==>  E[P_dec(z)f(z)] >= gamma' > 0`,

with `gamma,gamma'` polynomially positive in `1/sq(F)`, under the stated marginal-resampling construction.

The attack may disprove preservation for any positive `gamma'`; it may not change the loss, prior order, feature notion, or oracle-free requirement.

## Why this is the unique target

1. It is public and is required to pass from an oracle predictor containing `f(x)` to a feature distribution that does not access the realized target.
2. It is the earliest nonstandard SQ/discrepancy-to-random-feature bridge in the DAG.
3. It has complete finite probability-space semantics and supports an exact hand-checkable certificate.
4. Later Eq. (7)-to-(8), simultaneous-`rho`, and boosting/shared-`E` issues cannot be selected instead under the preregistered earliest-load-bearing rule.

## What a result on this target can and cannot establish

- A counterexample to this target is a `PROOF-STEP COUNTEREXAMPLE ONLY` unless it also instantiates every premise and negates the conclusion of Theorem 4.1 or 3.3.
- A repair must retain an oracle-free sampler independent of the realized target; allowing target labels in feature sampling is theorem drift.
- Even a certified repair of this step would leave the downstream C6/C7/C10 obligations open and would not automatically repair the main theorem.

## Amendment rule

The target is immutable. Any factual correction must be an appended, timestamped amendment stating whether repair/falsifier outcomes had been observed. No amendment is present at freeze.

