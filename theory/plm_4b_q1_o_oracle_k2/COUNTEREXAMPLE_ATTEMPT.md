# Frozen Normalization-Interface Falsifier

Status: `ONE PREREGISTERED FALSIFIER EXECUTED; NO CERTIFIED COUNTEREXAMPLE`.

This is the single falsifier frozen in the protocol.  A diagnostic non-hit is
not used to prove the theorem; every surviving case is discharged by the
analytic certificates cited below.

| Attack | Finding | Exact classification |
|---|---|---|
| irrational treatment sample | For `n=1,T_1=sqrt(2)`, naive `Q^n` enumeration contains no normalized vector | old shorthand incomplete; frozen pivot M1 remains defined |
| exact pivot | Rational test `T=(1/3,2/5,-7/11)` produced `P_1(Ta)=1` exactly | positive interface sanity check only |
| `T_{1:n}=0` | hyperplane is exactly empty | current estimator defined by zero fallback; probability `<=e^{-p_*n}` |
| near-degenerate nonzero `T` | pivot coordinate can be arbitrarily large | no Borel defect; on the good event objective comparison controls `hat a`, outside it clipping controls loss |
| floor persistently active | projection test and analytic inequality give `|tilde D-D_O|<=|hat D-D_O|` | no need to prove floor inactive |
| `lambda_O -> 0` | `lambda_O>0`; amplification is exactly `(d/r)w_z`, tolerance is `ell` | both appear in the all-`z` theorem and integrate to the frozen rate |
| `s=0` | `r=C_rad h_n>0` | no division by zero; singular terms integrate by radius floor |
| `a=0` | all `ad` terms vanish | no deterministic leakage |
| `y >> x` | only the product `ay` survives; bounded treatment-fit effects occur with stochastic factors | no `y^2` term is introduced |
| cap-active `d` | both `d<=B_pi` and `d<=K_d(y+r+rho_n)` remain available | the three danger inequalities still hold |
| exact normalization versus Borel selection | pivot enumeration is Borel and every enumerated vector is exactly normalized | no conflict |
| large normalized-weight norm | possible off the good event | objective comparison controls it on-event; clipped exceptional mass is exponential |

The exact CPU diagnostic covered 180 normalized budget/radius grid points.
The largest normalized ratios for the three dangerous inequalities were
`3.1403974`, `0.9598654`, and `0.88054621` under the diagnostic constants.
This numerical result is recorded only as a falsifier non-hit; equations
(3)-(5) of `RATE_ABSORPTION_PROOF.md` are the actual certificates.

No legal Q1/M1 instance falsifies the theorem, and no estimator replacement,
stronger assumption, or retuning was suggested or adopted.

