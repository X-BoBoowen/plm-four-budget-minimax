# H12 — End-to-end replay of the main theorem and headline formula

## Claim under audit

Under the exact model and Q1 order, the strict-interior expected-absolute-error minimax rate is, up to fixed-`rho` constants,

`n^{-1/2} + (a+s^2)(b+t^2) + (s wedge t)^2 + t(a wedge t) + s(b wedge s)`,

with the separate empty and saturation conclusions stated in Theorem 1.

## Quantifiers, assumptions, and dependencies

Replay all quantifiers in H1. The upper depends on H2–H5. The lower depends on H6–H11. The boundary part depends on H11 only. No internal verdict is an assumption.

## Locations and sources

- Candidate/Master Theorem 1, pp. 2–3; main derivation pp. 3–9; complete appendices pp. 10–28; proof-location index p. 28.
- Labels: `thm:main`, `eq:mainrate`, `eq:saturation`, `prop:upper`, `eq:other-lower`, `eq:budget-equivalence`.
- Primary sources are in `source_material/`; H2 is the only theorem-transfer leaf used as an external proof step.

## Step-by-step audit checklist

- [ ] Draw a dependency DAG from definitions to every headline term without reading an internal DAG.
- [ ] Verify H2 feeds only the empirical-process layer and no source theorem is stretched beyond its field.
- [ ] Verify H3/H4 construct legal fixed-pair rules and H5 supplies one global public rule.
- [ ] Verify H6–H10 each establish membership, observation closeness, target separation, and Q1 placement independently.
- [ ] Verify H11 combines scalar lower bounds without combining priors or samples.
- [ ] Match every theorem assumption to the proof location where it is used.
- [ ] Check that the main-text interpretation does not exceed the theorem: no computation, adaptation, confidence interval, uniform-in-`rho`, or practical-superiority claim.
- [ ] Check citation/attribution scope and restrained novelty wording against original sources.
- [ ] Recompute the E/I/S split and all headline constants that are explicit.
- [ ] State the strongest admissible counterexample attempt and its first failed prerequisite, if any.

## Boundary cases and likely failure points

Replay `n=1`; each zero budget; all ties; very large safe/unsafe radii; nonattained infima; singleton variance intervals; approach to saturation; and saturation itself. The strongest global risks are a hidden second proof leaf, a quantifier drift between upper and lower halves, an unhandled boundary, or a source/model collision.

## Falsifier / exact checks

Run all registered exact and mutation checks, rebuild and visually inspect the PDFs, verify hashes, and independently recompute at least one raw-law family without using the provided script. Treat all test passes as supporting evidence only.

## Verdict table

| Component | PASS | FAIL | NEEDS CLARIFICATION | Materiality / locator |
|---|---|---|---|---|
| Full model and quantifiers |  |  |  |  |
| Upper chain |  |  |  |  |
| Lower chain |  |  |  |  |
| Boundary theorem |  |  |  |  |
| Headline and interpretation |  |  |  |  |
| Source/attribution |  |  |  |  |

## Auditor questions


