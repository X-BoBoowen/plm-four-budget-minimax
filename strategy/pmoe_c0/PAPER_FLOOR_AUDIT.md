# PMOE-C0 ICLR Paper-Floor Audit

## Candidate story under audit

> Existing pMoE theory obtains sample efficiency only after assuming proper
> routing; characterize when joint task gradients create or fail to create
> this routing through one controlling mechanism.

## Area-Chair tests

1. **Technical closure risk.** Proving only Assumption 4.4 under extra
   conditions would close an ICML 2023 proof assumption, not automatically
   produce a 2026 paper-level explanation.
2. **Structural message.** A recovery/collapse phase transition or a single
   self-reinforcing potential could clear the floor. The source assumption
   itself supplies neither a margin, necessity statement, nor boundary.
3. **Standalone central theorem.** Without the conditional sample-complexity
   corollary, “eventually some expert weakly maximizes each class patch” has
   limited explanatory force because the witness may change over time.
4. **Model naturalness.** Patch routing and joint task-gradient training are
   ML-native. The one-discriminative-patch distribution, fixed Gaussian output
   weights, highly polynomial width/sample scales, and unspecified ties make
   transfer to modern pMoE nonautomatic.
5. **Validation floor.** A small CPU-scale trajectory could illustrate
   recovery or collapse, but it cannot certify the population-all-input
   quantifier or replace the central theorem.
6. **2026 relevance.** Chen et al. already proves joint sparse-MoE
   specialization in another model; Kawata et al. and Liao--Kyrillidis give
   newer dynamics mechanisms. A pMoE paper must isolate a genuinely distinct
   hard-patch-selection principle, not merely repeat staged specialization.
7. **Weakest plausible result.** A correct first-step drift or a two-expert
   toy recovery lemma is below the floor.

## Minimum credible stack

A paper-level result would need a quantitative recovery/collapse
characterization, a source-native positive theorem, a certified hostile
regime, and a downstream or design consequence, all controlled by one
mechanism. The current source exactness and dependency audits show that this
stack is not available without reformulating and repairing multiple parts of
the theorem.

## Verdict

The literal program “prove Assumption 4.4 under more assumptions” is below the
ICLR paper floor. A stronger characterization could be interesting, but it is
a new formulation requiring multiple independent bridges and is outside
PMOE-C0 authority. This paper-floor failure is corroborating, not the
controlling terminal because source support fails earlier.

