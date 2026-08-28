# Contribution deletion test

| Deletion | Remaining result | Independent paper value | Verdict |
|---|---|---|---|
| Delete O lower | One directional gap remains unmatched; full formula unsupported | P-only necessity may be an interesting lemma but cannot justify the stated characterization | Fatal to current paper claim |
| Delete P lower | Mirror of the preceding case | O-only necessity is insufficient for a four-budget matching law | Fatal to current paper claim |
| Delete both O and P lower | S02 lower plus S03-derived upper remain nonmatching | This is essentially the known gap plus interface bookkeeping | No independent ICLR paper |
| Delete saturation theorem | Strict-interior four-budget characterization remains | Core paper and conceptual message survive | Nonfatal; N9 is auxiliary |
| Delete measurable/M1 closure | An oracle-form upper and the lower characterization remain | Scientific core survives, but the stated native access/minimax theorem becomes incomplete | Major rigor loss, not novelty loss |
| Delete all-`n`/large-budget closure | Small-radius/asymptotic matching mechanism remains | Potentially publishable theory, but materially weaker and less clean | Nonfatal to concept, major completeness loss |
| Keep only matching formula | A displayed algebraic rate without mechanism/certificates | No; the formula is not evidence | Below paper floor |
| Keep only two counterexample rays | Demonstrates insufficiency of aggregate errors | A focused negative note may remain, but not the current complete paper | Below current ICLR floor |

## Indispensable stack

The minimum full-paper stack is:

1. both `O` and `P` necessity constructions;
2. the matching assembly with the TAME-derived upper;
3. enough access/measurability and model-membership detail to make the match a
   theorem rather than a rate heuristic.

Saturation and all-`n` closure improve completeness, but they do not create the
primary scientific increment.
