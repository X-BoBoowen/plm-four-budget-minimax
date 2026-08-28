# TTA-ENTROPY-N0 ICLR Paper-Floor Audit

## Area-Chair questions

1. **More than “entropy is not correctness”?** Algebraically yes at N2, because
   the full prediction marginal is equal; scientifically no, because the
   remaining ambiguity is precisely hidden conditional correctness under a
   lossy statistic.
2. **Standard domain-adaptation impossibility?** Yes.  It is a finite,
   fixed-update specialization of the established identifiability principle
   that an unlabeled marginal cannot determine a missing conditional.
3. **Only one update?** Yes.  The sign result is tied to one scalar
   entropy-quantile direction and one smooth loss.
4. **Artificial information restriction?** Substantially.  Full labeled
   source information distinguishes the worlds, and with target identities
   evaluates risk under the stated full-support covariate shift.
5. **Do real methods use only this interface?** Some scalar monitoring and
   prediction-score heuristics resemble it, but the audited primary safe-TTA
   and shift-monitoring work retains calibration examples, target inputs, or
   learned error proxies.  The restriction is not a universal native TTA
   interface.
6. **Changed understanding of detection versus action?** It supplies a clean
   illustration that a shift in predictive uncertainty is not an action
   certificate, but this principle is already explicit in monitoring and
   distribution-shift theory.
7. **Design principle?** Preserve information associating local confidence
   strata/features with correctness or explicitly assume proxy--loss
   stability.  This is sound advice, not a new sharp theorem.
8. **Source-verified natural phenomenon?** Collapse, harmful adaptation, and
   weak confidence proxies are documented.  No source establishes this exact
   eight-atom mechanism as a new natural phenomenon.
9. **CPU illustration?** A small demonstration could visualize the ambiguity,
   but it would not repair theorem identity or the deliberate coarsening.  No
   experiment is authorized or executed.
10. **Negative theorem alone sufficient?** No.  After removing optional
    positive results, it is a one-table instantiation of standard
    identifiability and is below the ICLR core-contribution bar.

## Strongest Reviewer-2 sentence

> This is the standard fact that a marginal of model predictions cannot
> identify an unobserved conditional loss, illustrated for one update after
> deliberately discarding the source features that would resolve covariate
> shift.

That sentence is accurate under the frozen interface and is reject-level.

## Verdict

The result fails paper-floor items 2, 4, 5, and 8 from the frozen protocol.
It also has an equivalent prior-work collision, which controls before this
independent floor failure.  No formalization/probe-design file is permitted.

