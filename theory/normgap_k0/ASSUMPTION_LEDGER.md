# NORMGAP-K0 assumption ledger

| item | status | audit consequence |
|---|---|---|
| base support bounded by `C` | source assumption | `C=sqrt(d)` for cube; polynomial in all frozen candidates |
| exact score at arbitrary real queries | source assumption | not identical to a Turing tolerance oracle |
| rank exactly one | frozen | all accepted calculations use `A=-lambda uu^T` with nonzero `u` |
| negative semidefinite reward | frozen | no PSD/higher-rank drift |
| accuracy `W_2<=1/4` | frozen | exact rounding margin one gives loss `1/16` |
| PARTITION NP-hardness | source theorem lineage | weak, not strong, and compatible with pseudo-polynomial DP |
| integer residual gap one | exact | drives source mass amplification |
| source penalty `d+5` | exact | sufficient for `200/201`; not the norm bottleneck by itself |
| polynomial matrix bit length | exact | does not imply polynomial numerical norm |
| bounded G1 coefficient magnitude | frozen grammar | makes `U=poly(N)` and DP polynomial |
| rational `lambda` | frozen grammar | bit length charged; transcendental Gibbs weights handled in log domain |
| G2 easy clean sampling | necessary, insufficient | score posterior can remain #P/NP hard |
| G2 score simulation | fatal gate | C3 fails here |
| polynomial mixture size | C2 definition | exponential component enumeration prohibited |
| useful G3 atom separation | output lower-bound necessity | otherwise target laws are not constantly separated |
| constant G3 hidden target mass | lower-bound necessity | forces `rho>=exp(-poly)` under polynomial energy range |
| `NP not subseteq BPP` | source hardness assumption | no new implication obtained in NORMGAP-K0 |
| one-way functions | Gupta et al. collision comparison only | their many-measurement posterior model does not prove rank-one result |

No hidden generative, planning, counting, membership, or posterior oracle is
treated as free.

