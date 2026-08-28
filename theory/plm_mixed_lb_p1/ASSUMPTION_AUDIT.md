# Assumption-Use Audit

| Assumption/object | First use | Exact role | Could be removed in this theorem? |
|---|---|---|---|
| `2n` i.i.d. observations | mixture tensorization | produces `N=2n` entrywise Gram power | no without changing source experiment |
| `X~Uniform([0,1])` | Walsh construction | supplies arbitrarily many bounded orthonormal characters | replacement spaces possible but unauthorized |
| fixed `d=1` | class definition | shows growth is resolution, not dimension | already strongest simple choice |
| Walsh values `±1` | PLM variance and channel match | makes `pi^2` constant and `pi mu` constant | essential to this family |
| Walsh orthogonality | pairwise Gram | kills `j!=j'` interactions | essential to this family |
| `alpha=1/64` | complexity and separation | keeps large dictionary within budget while preserving `rho^2` shift | constant could vary, but frozen |
| `rho=n^-1/16` | Core asymptotics | makes `N rho^2` diverge and fixes target sequence | frozen Core only |
| `p=ceil(e^{4N rho^2})` | mixture suppression | defeats diagonal second moment | essential to this family |
| binary `T` | exact variance and mass table | yields bounded constant-variance PLM law | frozen |
| binary `Y` | exact matched channel | yields finite four-cell kernel | frozen |
| common public classes | minimax embedding | prevents a class-description side channel | essential |
| upper-budget semantics | both memberships | permits intrinsic complexity below declared `rho` | source-exact |
| zero-boundary continuous extension | outcome membership | gives singleton stochastic budget zero | source-intended but must be disclosed |
| expected absolute loss | threshold reduction | directly converts test error to `L1` risk | source-exact |
| no computation restriction | quantifier audit | lower bound applies even to exhaustive estimators | source-exact |

No assumption is added after observing proof or search evidence.
