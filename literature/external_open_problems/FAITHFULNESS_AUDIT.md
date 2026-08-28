# SR-1 Faithfulness Audit

No candidate below was repaired with a new metric, class, oracle, threshold,
equivalence, or restriction.

## XOP-001

| Field | Primary-source statement | SR-1 restatement | Verdict |
|---|---|---|---|
| Learner/system | LeJEPA encoder through `h=f\circ g` | same | MATCH |
| Input/access | unlabeled positive observation pairs induced by the world | same | MATCH |
| Feedback/interaction | population alignment objective plus SIGReg Gaussian constraint | same | MATCH |
| Instance class | independent Gaussian latents, stationary additive-noise/OU transition, unknown nonlinear observation map | same | MATCH |
| Assumptions | measurable `h`; exact Gaussian output; population global optimum | same, with source-stated output dimension `m` | MATCH |
| Quantifier order | characterize objective optima under the stated world/learner | determine optimizer behavior for each dimension relation | LOGICAL RENDERING ONLY |
| Dimension regime | proved theorem uses `m=n`; limitation explicitly asks `m<n` and `m>n` | exactly `m<n` and `m>n` | MATCH |
| Target/conclusion | which subspace/superposition; collapse/redundancy | same alternatives, without a new metric | MATCH |
| Known result | orthogonal linear recovery at `m=n` | retained as boundary case | MATCH |
| Exact unresolved gap | interaction between dimension mismatch and representation behavior | same | MATCH |

**Faithfulness verdict:** PASS. The formal objective remains defined for
`m\ne n`; SR-1 does not impose continuity, smoothness, architecture, or a new
notion of superposition. Those omissions are scientific risks, not silently
filled assumptions.

## XOP-002

| Field | Primary-source statement | SR-1 restatement | Verdict |
|---|---|---|---|
| Learner/system | simultaneous LeJEPA/SIGReg objective | same | MATCH |
| Input/access | positive pairs from common stationary transition | same | MATCH |
| Feedback/interaction | alignment plus Gaussian/whitening-style simultaneous objective | same | MATCH |
| Instance class | i.i.d. latent coordinates from one arbitrary distribution with identical transition structure | same | MATCH |
| Assumptions | source's Sturm--Liouville operator conditions | no added condition | MATCH |
| Quantifier order | common distribution/transition implies common spectra and top first-harmonic span | rigorously establish that stated implication | MATCH |
| Dimension regime | `d` simultaneous outputs for `d` latents | same | MATCH |
| Target/conclusion | orthogonal rotation after shared monotone first-harmonic transform | same | MATCH |
| Known result | source sketches spectral ordering and cites SFA/Sturm--Liouville theory | retained | MATCH |
| Exact unresolved gap | rigorous treatment | same | MATCH |

**Faithfulness verdict:** PASS, but scientific gate E6 fails: faithful does not
mean non-routine.

## XOP-003

| Field | Primary-source statement | SR-1 restatement attempt | Verdict |
|---|---|---|---|
| Learner/system | encoder and action-conditioned predictor | same | MATCH |
| Input/access | stationary behavior-policy transition tuples | finite-sample access not specified | MISSING |
| Feedback/interaction | population squared prediction loss | finite-sample/training procedure unspecified | MISSING |
| Instance class | current theorem: invertible observations and linear Gaussian latent dynamics | “nonlinear or partially observed” has no selected class | MISSING |
| Assumptions | exact representation constraint and rich continuous predictor | which assumptions survive is unstated | MISSING |
| Quantifier order | every global minimizer in current model | extension quantifiers unstated | MISSING |
| Dimension regime | fixed latent/action dimensions in theorem | extension regime unstated | MISSING |
| Target/conclusion | joint representation/transition identifiability and quantitative errors | which guarantee to extend is not selected | MISSING |
| Known result | population, linear Gaussian, invertible-observation theorem | retained | MATCH |
| Exact unresolved gap | compound finite-sample/nonlinear/partial-observation direction | cannot be made exact without choices | FAIL |

**Faithfulness verdict:** FAIL at E2; any precise restatement would trigger E3
by supplying substantive source-unstated choices.
