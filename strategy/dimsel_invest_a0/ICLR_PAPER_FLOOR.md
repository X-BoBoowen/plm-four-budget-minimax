# DIMSEL-INVEST-A0 ICLR paper-floor audit

## Area-Chair questions

1. **Is the native problem relevant?** Yes.  It asks how much performance a
   fixed ERM can retain when trained on a small, deliberately selected,
   equal-weight subset of the original data.  That is a recognizable
   data-selection question, not geometry added after the fact.
2. **Why is an exact constant not automatically an ICLR paper?** A single
   constant explains neither dimension scaling nor a selector design
   principle.  Its proof may be mathematically sound while remaining a
   discrete-geometry note.
3. **Does a general theorem give an executable consequence?** T1/T2 would have
   supplied explicit/SDP count laws, but they are false.  A complete T3 would
   give a selector below the boundary and an impossibility design above it.
   That consequence is not currently available.
4. **Best one-sentence story.** `Existing exact cells suggest that the
   one-dimensional data-selection gain is dimension-stable, but the desired
   theorem would show a sharp dimension boundary because categorical moment
   control undergoes a two-mode feasibility transition.`  At present only the
   reversal cell, not the sharp boundary theorem, is proved.
5. **Are the inherited cells and partials enough?** No.  `F(2,3)`, `F(2,4)`,
   `F(3,3)`, dominant-mass and splitting partials remain an exact-cell
   collection.  A0's strict `(4,4)` counterexample improves the scientific
   signal but is still one counterexample cell.
6. **Minimum theorem that crosses the floor.** A matching T3 transition theorem
   with (i) a natural boundary quantity, (ii) an all-mass constructive upper
   regime, (iii) a strict parameterized lower regime, and (iv) an explicit
   selector/design consequence.
7. **Fallback if that theorem fails.** None is presently credible at the
   frozen bar.  A canonical splitting characterization has been separated
   from direct feasibility, and another exact cell or constants table is not
   an authorized fallback.

## Strongest accept and reject sentences

**Potential future accept sentence:** A matching transition law would resolve
the source's fixed-dimensional question, explain when equal-weight selection
ceases to enjoy the low-dimensional factor, and provide both a selector and a
sharp obstruction under the native access model.

**Current reject sentence:** The submission would contain several exact small
cells and one new rational counterexample, but no general transition, no
general selector and no novelty-cleared theorem distinct from sharp simplex
rounding.

## Floor verdict

`FAILS CURRENT ICLR PAPER FLOOR`.  This is a portfolio judgment, not a
statement that the exact mathematics lacks value.

