# K3-R1 Single-Falsifier Test Ledger

Status: `EXECUTED — ANALYTIC EVIDENCE CONTROLS`

| ID | Attack | Required certificate |
|---|---|---|
| F1 | additive/max eligibility difference | exact analytic frozen-constant family |
| F2 | corrected partition gap/overlap | Boolean proof plus boundary fixtures |
| F3 | max-unsafe with `q+X -> 0` | direct `max` implication and lower bound |
| F4 | O safe-interface mismatch | literal field audit against O-K2 |
| F5 | R safe-interface mismatch | literal field audit against R-K1 |
| F6 | `x=y` and safe equality | unique frozen action |
| F7 | zero budgets and `s=0,t=0` | partition/fallback boundary proof |
| F8 | small `n` | log-floor/clipping proof |
| F9 | `W/X` and selected envelope | analytic inequalities; exact rational diagnostic only |
| F10 | Q1 lift | per-`Gamma` Borel competitor; no minimax exchange |

The exact diagnostic will scan the budget algebra over `{0,1/16,...,1}^4` using rational arithmetic and separately reproduce an exact normalized additive/max predicate disagreement. A finite non-hit is never proof.

## Disposition

- F1: exact drift certified analytically for the frozen constants; an exact normalized proxy reproduced it.
- F2: analytic Boolean proof passed; `334,084` exact fixtures had zero violations.
- F3: direct max-radius implication proved `s>delta` or `t>delta` in the non-log case.
- F4--F5: exact authority interfaces matched.
- F6--F8: analytic boundary proofs passed; equality fixture reproduced exact eligibility.
- F9: analytic proof passed; `83,521` exact budget points had zero violations.
- F10: symbolic minimax audit passed.

No solver failure occurred. All finite non-hits retain diagnostic status.

