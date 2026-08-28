# K1 Proof Audit

| Gate | Evidence | Verdict |
|---|---|---|
| frozen estimator/tuning | byte-level import in strategy package | pass |
| U01 treatment fit | all-z approximate-LS proof, frozen `K_fit` | proved |
| U02 joint fit | exact curvature plus all-z represented process | proved |
| initial radius domination | deterministic/base part by `d`; general tail `d+w_z` retained | proved |
| U18 denominator | conditional expansion, lower/upper event, approximation cross terms, truncation | proved |
| U19 identity | direct six-term algebra with signs | proved |
| complete numerator | N01--N10, one-use ledger | proved |
| K0 calibration use | only uniform U15--U17 core; no inherited tail absorption | valid |
| all-z tail | explicit `R0,Rz`, finite nested event | proved |
| dangerous edit factors | Z03 and Z05 retained and integrated | proved |
| denominator perturbation | explicit Z01/Z04/Z06 decomposition | proved |
| U20 | every remainder absorbed into `q+bx+y^2` | proved |
| U21 | actual tail family integrated term by term | proved |
| U22 | clipping and endpoint failure | proved |
| 12 boundary regimes | analytic case audit | proved |
| unique falsifier | exact rational diagnostic plus analytic exclusion | no survivor |
| new deterministic rate | none | pass |
| new assumption/retuning | none | pass |

The strongest hostile point is that (N1) contains `d w_z/r`.  It is not
uniformly bounded by `d`, but its only uses generate `bd w_z/r` and
`d w_z^2/r`; their integrals are (A9) and (A10).  This is precisely why the
K0 tail-absorption prose could not be treated as an inherited lemma.

Scope conclusion: U01/U02 and U18--U22 are now certified for the frozen
R-safe Q1/M1 branch.  U23, O, all lower obligations and the full
characterization remain outside K1.
