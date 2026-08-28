# Phase 3B Final-Tournament Sanity Checks

No enumerator or numerical solver was implemented.

The transition families in `I01_COUNTERMODEL_ATTACKS.md` are decided by exact
symbolic calculations: deterministic transitions, two-action minimax regret,
linear feature means, and an analytic supremum over the full continuation
parameter box.  No finite-reduction theorem was available for a global search
over compatible transition kernels or policies, so a rational grid would not
constitute exact validation.

Accordingly, the code-first/test-first obligation was not triggered.  The
absence of a found square-root witness is explicitly recorded as a search
non-result, not as evidence for I01.
