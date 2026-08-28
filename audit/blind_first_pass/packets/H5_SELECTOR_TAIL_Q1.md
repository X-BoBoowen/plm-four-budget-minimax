# H5 — Public selector, fallback, tail integration, and Q1 lift

## Claim under audit

The publicly oriented four-cell rule selects O at `x<=y`, R at `y<x`, uses zero on unsafe cells, clips to `[-3,3]`, and achieves a fixed-pair risk at most `C_rho(q+X)`. The claim is then lifted to Q1 without exchanging minimax operators.

## Quantifiers, assumptions, and dependencies

All fixed legal public pairs, compatible laws, samples, budget boundaries, and `n>=1`. Dependencies: H3 and H4 expectation bounds; algebra (B.31)–(B.32); unsafe-cell implication (B.33); Borel definitions in Appendix A/B.

## Locations and sources

- Candidate/Master Appendix B, pp. 15–16, equations (B.19), (B.20), (B.30)–(B.33), label `app:upper-selector`; main pp. 3–4.
- No external selector theorem supplies the Q1 lift.

## Step-by-step audit checklist

- [ ] Confirm the four safe/unsafe cells are disjoint and exhaustive, including ties.
- [ ] Recheck the six weak-order cells proving (B.31), with no division at zeros.
- [ ] Derive selected-branch inequality (B.32) from the public orientation only.
- [ ] Re-derive both unsafe implications in (B.33) and confirm clipped-zero loss is bounded.
- [ ] Audit H3/H4 layer-cake endpoint treatment and expected-risk constants.
- [ ] Verify every selector input is public and every operation Borel.
- [ ] Place the constructed rule inside the fixed-`Gamma` infimum before taking the outer supremum.
- [ ] Confirm no common rule across distinct public pairs is claimed.

## Boundary cases and likely failure points

Inspect `x=y`, `bar s=eta`, `bar t=eta`, both branches unsafe, all budgets zero, `n=1`, and `delta^2` relative to `q`. Likely failures are a gap/overlap between cells, an unpublic safety predicate, a layer-cake remainder that is not rate-dominated, or a hidden `sup/inf` exchange.

## Falsifier / exact checks

Enumerate rational budget grids including all zero/tie faces to test (B.31)–(B.33). A grid non-hit is not proof; a violating rational tuple is a candidate exact falsifier requiring algebraic confirmation.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Four-cell partition |  |  |  |  |
| Selector algebra |  |  |  |  |
| Unsafe fallback |  |  |  |  |
| Tail integration |  |  |  |  |
| Q1 lift |  |  |  |  |

## Auditor questions


