# R-Route Term Ledger

Status: `INVENTORIED, NOT PROVED — TERMINAL D`.

The algebraic identity requiring later independent certification is

```
D(hat beta_R-beta_0)
 = P1 epsilon(u-e_pi) - P1 r_m(u-e_pi)
   + beta_0{P1 u e_pi-P1 e_pi^2},
D=P1(u-e_pi)^2.
```

| R-ID | Term/step | Required certificate | Dependency | Status |
|---|---|---|---|---|
| R01 | `hat m` measurability | exact sigma-field at each optimization stage | U24,S01-S03 | NOT EXECUTED |
| R02 | comparator objective | expand D2 outcome and D1 `m0` processes | U05-U08,U15 | NOT EXECUTED |
| R03 | `tilde m-m0` | expand beta, pi and mu fit errors term by term | U01-U02,U07 | NOT EXECUTED |
| R04 | objective distance | retain lambda and tolerance | R02-R03,U24 | NOT EXECUTED |
| R05 | two-sample calibration | insert `Pm0f` and both empirical centers explicitly | R02,R04 | NOT EXECUTED |
| R06 | random fitted difference | substitute `f=hat pi-g_pi` only after uniform conditional event | U01,U08,R05 | NOT EXECUTED |
| R07 | fixed approximation remainder | Cauchy/Bernstein with `g_pi-pi0` | U07,R05 | NOT EXECUTED |
| R08 | denominator `Delta_n` | list `P1(u^2-v)-2P1ue+(P1-P)e^2` and decompose e | U05-U08,R06-R07 | NOT EXECUTED |
| R09 | truncation | prove denominator >=v-/2 on the same event | R08 | NOT EXECUTED |
| R10 | exact numerator | independently expand every sign and factor | R09 | NOT EXECUTED |
| R11 | `P1 epsilon u` influence | compare denominators to v | R08-R10 | NOT EXECUTED |
| R12 | `P1 epsilon e_pi` | conditional Bernstein with fitted e fixed by D2 | U08,R10 | NOT EXECUTED |
| R13 | `P1 r_m u` | condition on D2,X1:n; use empirical norm of r_m | R01,R04,U08 | NOT EXECUTED |
| R14 | `P1 r_m e_pi` | split fitted and approximation parts; invoke R05-R07 | R05-R07 | NOT EXECUTED |
| R15 | beta `P1ue_pi` | multiplier ledger and approximation split | U05,U07,R08 | NOT EXECUTED |
| R16 | beta `P1e_pi^2` | quadratic ledger; retain any noncancelling first order | U06-U07,R08 | NOT EXECUTED |
| R17 | rate absorption | assign every term to `q+bx+y^2`, including h, tau, lambda | R11-R16 | NOT EXECUTED |
| R18 | expectation | level-z integration and failure contribution | R17,U21-U22 | NOT EXECUTED |

Any surviving first-order term would trigger the rate-change gate; none was
searched for after Terminal D.

