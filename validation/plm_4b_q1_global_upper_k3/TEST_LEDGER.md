# K3 Falsifier Test Ledger

Status: `EXECUTED — DIAGNOSTIC ONLY — ZERO TARGET-LEVEL VIOLATIONS`

The sole K3 falsifier has one analytic component and one exact-rational diagnostic component. Grid non-hits never certify a continuum inequality.

| ID | Attack | Exact pass condition | Evidentiary role |
|---|---|---|---|
| F1 | four-cell overlap/gap | exactly one cell for every tested public point | transcription check |
| F2 | `x=y`, safe equality, zero budgets | frozen tie/equality action reproduced | boundary check |
| F3 | selector envelope | `T_selected<=2W`, with a separate `W=0` check | exact rational falsifier |
| F4 | `V/W` | `V<=W<=4V` | exact rational falsifier |
| F5 | `V/X` | `X<=5V` and `V<=6X` | exact rational falsifier |
| F6 | false unsafe shortcut | exhibit premises with `h<=delta` but not `s>delta` | analytic counterexample to shortcut only |
| F7 | repaired fallback | analytically verify `h>delta/2` is paid by `q`, else unsafe forces `s>eta/2` or `t>eta/2` | proof audit |
| F8 | Q1 typing | verify construction is per fixed `Gamma`; no `sup/inf` exchange | symbolic audit |

The rational scan uses every quadruple in `{0,1/16,...,1}^4`, exact fractions, and no floating-point comparison. It attacks algebra only; it does not enumerate distributions or claim to verify branch theorems.

## Execution disposition

- F1--F5: passed by analytic proof; F3--F5 additionally had zero exact-grid violations.
- F6: the shortcut was falsified; it is not used in the completed proof.
- F7: the repaired exhaustive fallback proof passed on both public sides.
- F8: the symbolic quantifier audit passed.
- Runtime/tool failure history: the system `python` alias was an unavailable store placeholder; this was recorded as an environment issue and not interpreted mathematically. The bundled exact-arithmetic runtime then completed normally.

The observed non-hit is not proof; the named analytic files supply the certificates.
