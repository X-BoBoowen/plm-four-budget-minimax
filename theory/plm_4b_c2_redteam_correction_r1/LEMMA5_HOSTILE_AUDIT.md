# Lemma 5 Hostile Audit

## Reviewer-2 attack table

| Attack | Test | Result |
|---|---|---|
| infinitely many shells | remove fixed envelope | succeeds against old C2 field; blocked by E2 `B_H<infinity` |
| hidden `log n` | track `J`, `sqrt(j/n)`, `j/n` | absorbed by `h_n`, no rate log remains |
| range term omitted | retain `x_j/n` from Lemma 4 | absorbed by `delta^2`; deletion mutation must fail |
| variance term too large | retain `R_j sqrt(x_j/n)` | `sqrt(x_j/n)<=C delta` |
| centered-class Rademacher term ignored | calculate centering term | at most `h_n R_j` (or `B_H h_n R_j`), absorbed |
| square process needs fourth moment | use `f^4<=B_H^2f^2` | fixed envelope suffices |
| sub-r0 rescaling | inspect inner ball | none; `delta>=r0`, actual class is queried at `delta` |
| star-shapedness smuggled | search derivation for `f/||f||` or scalar closure | absent |
| confidence sum diverges | sum both processes over all shells | `<e^{-z}` under `z+2j+log8` |
| `n=1` fails shell arithmetic | set `h_1=1` | all count/range terms are fixed constants in `delta^2` |
| zero stochastic budget creates `0/0` | set `s=0` or `t=0` | positive `h_n` radius; no zero-radius quotient |
| joint class inherits complexity by assertion | replay orthogonal localization | separate scalar plus outcome-class bound closes it |
| extra radius factor in J_mu | retain `C_rho R` in outcome radius | fixed `C_rho` is absorbed; linear in `R` remains |

## Exact failure mode if the repair were still wrong

The most likely remaining failure would be an unregistered range/envelope dependence, not target range or lower-family algebra. The complete proof makes every range constant an explicit function of `(B0,B_G)`. The second most likely failure would be an incorrect local-complexity transfer to `J_mu`; the orthogonal identity and separate positive-radius calculation prevent that transfer from being assumed.

## Mutation obligations

1. Delete the E2 candidate envelope: maximum-shell and range obligations reopen.
2. Delete the maximum-shell definition: finite union and `j/n` absorption reopen.
3. Delete confidence allocation/geometric sum: probability obligation reopens.
4. Delete multiplier or square range line: Lemma 4 mapping obligation reopens.
5. Replace the complete derivation by “Young gives the result”: proof-completeness obligation reopens.

## Controlling verdict

`CLOSED-A SUBJECT TO MANUSCRIPT INTEGRATION AND MUTATION REPLAY`. No extra logarithm, radius factor, or assumption was found after the exact shell calculation.
