# TTA-ENTROPY-N0 Final Decision

## Single controlling terminal

> `KILL — DIRECT OR EQUIVALENT PRIOR-WORK COLLISION`

## Gate trace

1. **Authority/integrity:** PASS.  All required R4/PMOE authority hashes match;
   historical non-reopening boundaries are preserved.
2. **Construction validity:** PASS for cross-entropy and the frozen
   coarsened-summary interface.  All probabilities, calibration identities,
   covariate-shift conditions, observation equalities, update direction, and
   derivative signs have exact certificates.
3. **Claim level:** N2 is legally supported.  The full target prediction
   marginal, not merely entropy, is equal across the worlds.
4. **Collision:** FAIL.  Garg et al. (ICLR 2022) supply the central
   target-conditional identifiability theorem and a two-compatible-conditional
   proof with confidence/negative-entropy performance prediction; taking the
   target functional to be the fixed update's loss contrast is an immediate
   specialization.  Ben-David et al. (AISTATS 2010) supply the general
   indistinguishable-domain/opposite-adaptation lineage.  Under the frozen
   rule that routine coarsened-statistic specializations count as equivalent
   collision, terminal 4 controls.
5. **Paper floor, independently:** FAIL.  The normal full-source interface
   distinguishes the worlds, the lower bound is the standard zero-TV decision
   lemma, the result covers one update and one smooth loss, and the missing
   proxy--loss association is already explicit in TTA monitoring work.
6. **One bridge:** the narrow negative core uses one bridge, but a paper-level
   sharp boundary would need an independent positive/minimal-information
   bridge.

## Scientific meaning

The exact construction shows that perfect source calibration plus the full
target prediction marginal does not determine whether one fixed
entropy-quantile temperature step locally improves target cross-entropy when
the certificate has retained only the source calibration summary.  It cleanly
separates shift detection in predictive uncertainty from an action guarantee
under that interface.

## Scientific non-meaning

It does not show that all unlabeled TTA is impossible; that entropy matching
always harms; that target features or retained source labels are useless; that
zero-one risk reverses; that a minimum information boundary was found; or that
R4-C03 is repaired.  It creates no novelty or scientific-allocation credit.

## Formalization/probe status

`FORMALIZATION_AND_PROBE_DESIGN.md` was not created because the collision and
paper-floor gates failed.  No probe, proof, solver, symbolic/numerical task,
experiment, Idea, Program, abstract, or paper was designed or executed.

## State

- `TTA-ENTROPY-N0`: closed under terminal 4, zero credit.
- `R4-C03`: remains `KILL — EXACT FINITE OBSERVATIONAL-SIGN CONTRADICTION`;
  no repair or revival.
- pMoE / `PMOE-C0` / `R4-C02`: closed, zero credit.
- progress: `12%`.
- operational control: Q3/null; no automatic scientific pivot.

## Next PI decision boundary

The only next decision requested is whether to accept this terminal-4 kill and
continue Q3/null control.  Acceptance does not itself authorize search, source
intake, formulation, probe, proof, experiment, Idea, Program, abstract, or
paper.
