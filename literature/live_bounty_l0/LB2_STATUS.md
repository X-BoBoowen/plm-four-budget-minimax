# LB2 live status

## Legal status

> `CURRENTLY UNRESOLVED — QUALIFIED`

Cutoff: `2026-08-12T23:59:59+08:00`.

## Exact live questions

For finite binary concept classes in realizable central approximate-DP PAC
learning, the 2026 invited source asks for a quantitative characterization of
private sample complexity and, more concretely, for finite classes with
`log|C|` superpolynomial in `VC(C)` whose private sample complexity is
`Omega(log|C|)` under a legitimate fixed parameter regime.

The source is itself a current primary statement of openness, published at COLT
2026. The live audit found no later theorem by the cutoff that claims either a
generic `poly(VC,log*Ldim)`-type upper bound or the requested
`Omega(log|C|)` finite-class approximate-private lower bound.

## Closest theorem comparison

| Work | Input/privacy | Quantitative conclusion | Why it does not resolve LB2 |
|---|---|---|---|
| Lyu 2025 | arbitrary Littlestone class, approximate central DP | generic PAC upper `tilde O(d^5 log(1/(delta beta))/(epsilon alpha))` | polynomial in `Ldim`; it is a source baseline, not the requested characterization/separation |
| Yan 2025 | all VC-one classes, approximate central DP | nearly matching `tilde O(log* Ldim)` upper/lower scale | closes the VC-one cell and rules it out as a hard-family route; does not cover growing VC |
| Alon–Livni–Malliaris–Moran 2019 | arbitrary binary classes, improper approximate DP allowed | quantified `Omega(log* Ldim)` lower | source baseline; much smaller than `log|C|` in candidate regimes |
| Feldman–Xiao 2014 | pure DP/communication | strong separations and representation result | privacy notion differs; the paper also exhibits pure/approximate separations, so the reduction cannot be imported |
| Bun–Cohen–Desai 2024 | efficient learners under cryptographic assumptions | runtime separation | not an information-theoretic sample-complexity lower bound |

## Qualification and limits

The status is supported by the source's explicit 2026 theorem frontier, not by
search non-hit. The search non-hit only checks for a later collision and receives
zero novelty credit. LB2 is probe-eligible under the exact frozen lower-bound
fork. This status does not imply that a natural direct-product construction is
hard or that a proof exists.
