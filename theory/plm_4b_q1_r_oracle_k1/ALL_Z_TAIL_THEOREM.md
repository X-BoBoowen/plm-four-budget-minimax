# Complete All-z R Tail Theorem

Status: `PROVED FOR THE FROZEN R-SAFE M1 ESTIMATOR`.

Let

`r=bar t`, `d=d_all`, `w_z=sqrt(z/n)`,
`ell=sqrt(tau_n/lambda_R)`.

Define

`R0=bd+y^2+r^2+lambda_R d^2+tau_n+ell(b+r)`,                         (T0)

and

`Rz=(1+b+d+y+r)w_z+(bd/r)w_z
    +(1+d/r)w_z^2+w_z^3+ell w_z`.                                  (Tz)

Then frozen-DAG constants `c,K` exist such that, for every fixed legal Q1/M1
R-safe pair, every legal law, every `n`, and every `1<=z<=cn`,

`Pr(|hat beta_R-beta0|>K{R0+Rz})<=K exp(-z)`.                       (TAIL)

For small `n` where the confidence interval is empty, the statement is
vacuous and the expected-risk proof uses clipping.  Enlarging the fixed `K`
makes the `n=1,z=1` version valid as well.

## Proof

Intersect the K0 D2-fit/R-process, D1-covariate, D1-treatment and D1-outcome
events with the initial-fit and denominator events proved in this package.
The finite allocation and iterated deconditioning leave failure
`K exp(-z)`.  On the intersection, the denominator lies in
`[v_-/2,K_den]`, so truncation is inactive.  Insert the one-use ledger bounds
N01--N09 into the exact identity, divide by `D`, and compare N01 to the
influence average using (IP).  Constants are absorbed only into the frozen
regularity-dependent `K`; the displayed budget/confidence factors remain.
Final clipping cannot increase absolute error because `beta0 in [-3,3]`.

## Explicit leakage audit

- `d_all sqrt(z/n)` is present in Z02.
- `b d_all sqrt(z/n)/bar t` is present in Z03.
- `d_all z/(n bar t)` is present in Z05; hence the requested
  `z/(n bar t)` dependence is not hidden.
- `z^{3/2}/n^{3/2}` is present as Z06.
- quadratic confidence `z/n` is present as Z04.
- no `log n/sqrt n` term has been suppressed; logarithms occur only through
  `r>=C_rad h_n` and are audited after integration.
- the active cap creates no constant tail term: `d<=B_all` and also always
  `d<=K_d(x+y+r+rho_n)` because `d` is a minimum.

The theorem deliberately makes no rate-absorption claim; that is proved
separately from the actual `(T0,Tz)`.
