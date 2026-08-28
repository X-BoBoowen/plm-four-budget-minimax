# Research Charter

Last updated: 2026-08-08

## Mission

Build an evidence base for identifying theoretical machine-learning problems whose contribution could be central to an ICLR submission, whose importance is visible in actual ML phenomena, and whose validation does not require large-scale GPU computation. Phase 0/1 maps the frontier and tests whether gaps are real; it does not select an idea, propose a main theorem, or start a proof.

## Non-negotiable criteria

1. **ICLR-facing ML relevance.** A direction must bear on a current learning phenomenon, model class, algorithm, evaluation practice, or deployment concern that the ICLR community can recognize. Pure mathematics without a concrete ML consequence is out of scope.
2. **Theory-centered contribution.** The anticipated value must be a characterization, sharp boundary, lower bound, impossibility result, mechanism, or explanation rather than an empirical benchmark alone.
3. **No large-compute dependency.** CPU toy experiments, exact enumeration, synthetic counterexamples, numerical checks, and symbolic computation are admissible. Claims that can only be tested with frontier-scale training are not suitable for this project.
4. **Novelty, significance, and correctness are joint gates.** Failure on any one gate is a kill or pivot condition; tractability alone is not a reason to continue.
5. **No sunk-cost protection.** Time already invested does not increase a direction's priority.

## Kill / pivot policy

A direction is killed or pivoted when any of the following is established: a closest work already proves the operative result under comparable assumptions; the remaining delta is primarily a constant or routine extension; the ML consequence disappears under realistic parameter regimes; the core phenomenon needs unavailable compute to distinguish; the intended claim conflicts with a sound lower bound; or repeated formulation-variant searches show high collision risk with no crisp differentiator. Death and pivot reasons must be logged with evidence and can be reversed only by new primary-source evidence.

## Evidence required before Idea Generation

A gap may enter the next-stage tournament only after: (i) a precise unresolved statement is separated from a vague topic; (ii) at least two independent primary sources support that unresolved status or the ingredients of the inference; (iii) an explicit counter-search finds and evaluates at least one source or viewpoint that could close the gap; (iv) 3-6 closest works are related at the level of assumptions and conclusions; (v) alternative terminology and neighboring communities have been searched; (vi) likely theorem value and ML consequence are articulated without novelty claims; and (vii) CPU-only falsification or sanity checks are plausible.

## Phase boundary

This round may rank investigation order but may not choose a final idea, assert bibliographic priority for a gap, invent a theorem statement, begin proofs, or draft a paper abstract/introduction.
