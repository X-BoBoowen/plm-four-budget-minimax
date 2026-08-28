# Complete R Numerator Ledger

Notation: `r=bar t`, `d=d_all`, `w=w_z`,
`ell=sqrt(tau_n/lambda_R)`, `h_pi=hat pi-g_pi`, and
`r_pi=g_pi-pi0`.  On the nested event,

`||e_pi||_2+||e_pi||_n <=K(y+r+w+rho_n)`,                            (N0)

and the K0 objective comparison gives

`||r_m||_n<=K{d+w+d w/r+ell}`.                                      (N1)

The factor `d w/r` in (N1) is retained.

| ID | Exact term | Sigma-field and bound | Rate IDs used once |
|---|---|---|---|
| N01 | `P1(epsilon u)` | condition on D1 `(X,T)`; `<=K w` | Z01 |
| N02 | `-P1(epsilon e_pi)` | `e_pi` fixed by D2, outcome-centered; `<=K{(y+r)w+w^2}` | Z02, Z04 |
| N03 | `-P1(r_m u)` | condition on `F2 vee sigma(X1:n)`; weighted Hoeffding plus (N1): `<=K{dw+w^2+d w^2/r+ell w}` | Z02, Z04, Z05, Z07 |
| N04a | `P1(r_m h_pi)` | K0 uniform calibration before fitted substitution; `<=K{y^2+r^2+w^2+lambda_R d^2+tau_n}` | D02--D05, Z04 |
| N04b | `P1(r_m r_pi)` | empirical Cauchy with `||r_pi||_n<=K(b+w)` and (N1) | D01, D05, Z02--Z05, Z07 |
| N05 | `beta0 P1(u e_pi)` | fitted-index conditional Bernstein; `<=K{(y+r)w+w^2}` | Z02, Z04 |
| N06 | `-beta0 P1(e_pi^2)` | norm comparison and (N0); `<=K{y^2+r^2+(y+r)w+w^2}` | D02, D03, Z02, Z04 |
| N07 | `(D^{-1}-v^{-1})P1(epsilon u)` | `DENOMINATOR_CERTIFICATE.md`, (D4) | Z01, Z04, Z06 |
| N08 | fixed approximation inside N04b | the exact expansion below | D01, D05, Z02--Z05, Z07 |
| N09 | approximate-minimizer tolerance | `ell(b+w)` and `tau_n` | D05, Z07 |
| N10 | truncation/failure | inactive on event; clipped loss `<=6` off event | D06 |

## Required propensity split

The only mixed edited-propensity term is decomposed before bounding:

`P1(r_m e_pi)=P1(r_m h_pi)+P1(r_m r_pi)`.

The K0 uniform calibration at `h_pi` gives

`|P1(r_m h_pi)|
 <=K{||h_pi||_2^2+(r+w)^2
      +lambda_R(d+r+w)^2+tau_n}`

`<=K{y^2+r^2+w^2+lambda_Rd^2+tau_n}`.                               (N2)

For the deterministic represented comparator, fixed-function Bernstein gives

`||r_pi||_n<=K(b+w)`.

Combining this with (N1), without identifying empirical and population
norms, gives

`|P1(r_m r_pi)|
 <=K[bd+bw+(bd/r)w+dw+w^2+(d/r)w^2+b ell+ell w]`.                    (N3)

Equation (N3) is the unique source of the dangerous Z03 term.  It is not
absorbed at this stage.

All conditional empirical norms are denoted `||.||_n`; all approximation
budgets are population `L2` norms; and each noise inequality states the
conditioning sigma-field.  No quantity appears in two absorption rows.
