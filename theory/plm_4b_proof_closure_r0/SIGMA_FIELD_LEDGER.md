# R-Route Sigma-Field Ledger

Status: `FROZEN INVENTORY, NOT A PROOF`.

Let

- `S1=sigma(D2)`;
- `S2=sigma(D2,X_1,...,X_n)`;
- `S3=sigma(D2,X_1,...,X_n,T_1,...,T_n)`.

| ID | Object | Measurability required | Centered variables still available | Forbidden inference | Status |
|---|---|---|---|---|---|
| S01 | `hat beta_0,hat mu,hat pi` | S1 | all D1 residuals conditional on their covariates | joint code measurability across Gamma | NOT EXECUTED |
| S02 | `tilde m(X_1:n)` and selected `hat m` | S2 if the R objective uses only D2 outcomes and D1 covariates | D1 `u_i` and outcome noise remain centered | conditioning on D1 T/Y while claiming independence | NOT EXECUTED |
| S03 | O selected `hat a` | S3 and D2 | D1 outcome noise remains centered given S3 | claiming treatment residual remains random after S3 | NOT EXECUTED |
| S04 | `f=hat pi-g_pi` | S1 | D1 processes can be evaluated uniformly then substituted | using a pointwise event for a random f | NOT EXECUTED |
| S05 | `r_m=mhat-m0(X_1:n)` | S2 | `u_i r_{m,i}` centered and conditionally independent | treating empirical norm as population norm without a bound | NOT EXECUTED |

Per-pair M1 can make the relevant approximate optimizers Borel on each fixed
pair.  It does not supply Q2 joint Borelness in the class tag.

