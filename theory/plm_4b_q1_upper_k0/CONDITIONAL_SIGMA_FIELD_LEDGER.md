# Conditional Sigma-Field Ledger

Let `F2=sigma(D2)`, `FX=F2 vee sigma(X_1,...,X_n)`, and
`FT=FX vee sigma(T_1,...,T_n)`.

| Stage | Frozen objects | Still random and centered | Legal uses | Forbidden use |
|---|---|---|---|---|
| D2 process stage | public pair and law only | all D2 observations | uniform suprema over represented classes | substituting a D2 fit into a pointwise event |
| D1 covariate stage | D2 fits; hence `hat pi`, `tilde m` as functions | D1 covariates | uniform `m0f`, `f^2`; fixed-function norm of `tilde m-m0` | freezing D1 X before proving its empirical event |
| D1 treatment stage (`FX`) | D2 and D1 covariates; `hat m` is now fixed | independent `u_i` with `E[u_i|X_i]=0` | weighted Hoeffding for `P1 r_m u`, denominator cross terms | conditioning on `T_1:n` |
| D1 outcome stage (`FT`) | D2, D1 covariates and treatments; all weights fixed | independent `epsilon_i` with `E[epsilon_i|X_i,T_i]=0` | weighted Hoeffding for `epsilon u`, `epsilon e_pi` | conditioning on `Y_1:n` |

The R edit objective uses D2 outcomes and D1 covariates only.  Consequently
`hat m` is `FX`-measurable and does not destroy treatment centering.  The
D2-selected index `hat pi-g_pi` is inserted only after a uniform event over
all represented `f in Delta G_pi` has been established.  Conditional bounds
are deconditioned by the tower property, never by identifying the two sample
halves.

