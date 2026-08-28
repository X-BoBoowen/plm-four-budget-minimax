# Research Question

Last updated: 2026-08-09 (Phase 1R2 mapping; no direction selected)

## Overall research mission

Which current machine-learning phenomena admit a theoretically sharp, practically interpretable explanation or boundary that remains credible after closest-work and counterevidence review, is relevant to ICLR, and can be developed and stress-tested without large-scale GPU computation?

This is a mission-level question, not a selected research problem.

## Problem types under investigation

- Missing characterizations, lower bounds, and impossibility boundaries around modern learning phenomena.
- Assumption gaps where existing theorems rely on symmetries, realizability, distributions, widths, horizons, or feedback models far from the practice they are used to explain.
- Theory-practice gaps in transformer/ICL behavior, test-time computation, representation learning, feature learning, optimization dynamics, generalization, generative models, uncertainty/shift, reinforcement or online learning, synthetic-data feedback, preference learning, and multimodal representations.
- Conflicting theoretical predictions and unexplained phase transitions that can be separated by analysis or small-scale computation.

## ICLR relevance test

A problem is in scope only if a plausible resolution would change at least one of: how an ML method is understood; which assumptions practitioners should trust; which regimes an algorithm can or cannot succeed in; how a model or data pipeline should be designed; or how an observed failure should be interpreted. The connection must survive a hostile-reviewer explanation without relying on scale alone.

## Temporarily excluded low-value problem types

- Routine application of an existing general theorem to a renamed model.
- Constant-factor or logarithmic improvements with no changed qualitative conclusion.
- Bounds whose operative regime is vacuous for the motivating ML system.
- Purely empirical leaderboard questions or directions requiring frontier-scale retraining.
- Pure mathematics with an ornamental ML example.
- Questions whose only support is an author's future-work sentence or an unsuccessful search.

## Open questions for later convergence

- Which gaps remain after formulation-variant and neighboring-community collision searches?
- Which surviving gaps can support a sharp boundary rather than only another upper bound?
- Which assumptions are both mathematically tractable and faithful enough to change ML understanding?
- Which CPU-only falsification tests best distinguish competing explanations?
- Which single gap should precede the others in Idea Generation? This decision is explicitly deferred.

## Failure-informed Round 2 formulation questions

Three mapping-level questions survived observable-interface, finite-obligation,
single-breakthrough and preliminary-collision gates.  They are not selected
Ideas or candidate theorems:

1. **R2-G01 — MoE causal-proxy boundary.**  Under an explicitly encoded MoE
   and native expert-ablation target, does the validity of routing statistics
   change sharply with redundancy and balancing scope, or do the 2026 negative
   audits extend across those regimes?
2. **R2-G02 — multistage deletion history.**  For a declared training map and
   explicit trace interface, is there a strict information hierarchy between
   final-state-only access and rollback-equivalent history for identifying the
   delete-then-retrain counterfactual?
3. **R2-G03 — curriculum/LR mechanism.**  For finite ordered training maps,
   when is the curriculum--learning-rate interaction fully scalar exposure
   weighting, and when does noncommuting curvature add an irreducible order effect?

The next research question is not which record to choose.  It is whether each
formulation is theorem-level distinct from its closest 2025--2026 causal-audit,
history-unlearning or random-reshuffling neighbor.  A direct collision removes
that record without replacement.

## Controlling PLM question after PLM-4B-UPPER-R1

The PI-approved Formal Idea is **Capacity-Truncated Cross-Interactions in
Black-Box Semiparametric Estimation**. The validated scientific question is
whether the frozen Appendix A.1 four-budget minimax risk admits the sharp
capacity-truncated lower law already proved in K2 together with a
publication-grade global upper under the identical public-class interface.

R1 does not answer the upper question positively. Its frozen exact-score
selector fails on a rational singleton class pair because D can have a small
budget score and an identically zero normalization. The next unresolved
question is therefore narrower: can a *pre-registered denominator-safe,
budget-only selector* close the global upper without adding class
measurability, oracle, consistency, or structure assumptions? No such phase is
currently authorized.
