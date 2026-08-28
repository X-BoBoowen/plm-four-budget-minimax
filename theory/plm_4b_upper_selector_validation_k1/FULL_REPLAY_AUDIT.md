# Full O/R Replay Audit

This replay begins from the repaired empirical radii and the frozen tuning.
It does not treat the earlier K2 certificate as a substitute for checking the
new constants.

## O: B.12 through B.20

Set `r=bar s`, `d=d_pi`, `w=sqrt(z/n)`,
`lambda=(r/d)^2`, and `ell=sqrt(tau_n/lambda)=rho_n d/r`.
On the O-safe cell:

\[
 r>0,\quad d\ge8r,\quad 0<\lambda\le1/64,
 \quad d\le B_\pi,\quad d\le8(y+r+\rho_n). \tag{O.1}
\]

1. **B.12 benchmark.** On the Bernstein event `D_0=P_1(Tu)>=v_-/2`,
   `a_0=u/D_0` is exactly normalized. Uniform multiplier and square-process
   bounds give
   `H_mu(a_0)<=K_7(r^2+w^2)`. This step does not depend on `K_d`.
2. **B.13 empirical bridge.** The repaired (E.3), denominator Lipschitz
   algebra, and cap-active/inactive split give
   `||tilde a-a_0||_n<=K_8^*(d+w)`, including cap equality.
3. **B.14--B.15 objective comparison.** Approximate optimality and
   `H_mu>=0` give
   \[
    \|\widehat a-\widetilde a\|_n
    \le K\{d+w+(d/r)w+\ell\},
   \]
   \[
    H_\mu(\widehat a)\le K\{r^2+w^2+\lambda(d+w)^2+\tau_n\}.
   \]
   Here `sqrt(lambda)=r/d` exactly; `K_d=8` introduces no missing factor.
4. **B.16--B.18 calibration and raw loss.** Exact normalization yields the
   five-term identity. The only amplified terms after source mapping are
   `(ad/r)w` and `(d/r)w^2`; there is no standalone `(d/r)w`,
   `(d/r)w^3`, or `lambda^{-1}w^2`. Projection cannot increase loss.
5. **B.19 absorption.** The deterministic relations are now exact:
   \[
    h_n^2\le2q,\quad r\ge C_{\rm rad}h_n,\quad
    d\le B_\pi,\quad d\le8(y+r+\rho_n),\quad
    \lambda d^2=r^2.
   \]
   They imply `r^2<=K(x^2+q)`, `ad<=K(ay+x^2+q)`,
   `(ad/r)q<=K(q+ay+x^2)`, and
   `(d/r)q^2=d/(nr)<=Kq`. Since `ell=rho_n d/r`, its products obey the
   same split. No step requires a larger `K_d`.
6. **B.20 expectation.** Pointwise-in-`z` tail bounds integrate termwise;
   nested events are unnecessary. The interval below `z=1` uses the `z=1`
   threshold, the strict upper tail uses clipped loss at most six, and an
   empty certified interval (`c_2n<1`) is absorbed by `q`. The event `Z_T`
   is handled separately by (S.3), giving
   \[
    \sup_{P\in\mathcal P(\Gamma)}
    E_P|\widehat\beta_O-\beta(P)|
    \le C_O^\dagger\{q+ay+x^2\}. \tag{O.2}
   \]

The argument remains valid for zero budgets because `r=C_rad h_n>0`; no
division by zero occurs.

## R: B.21 through B.30

Set `r=bar t`, `d=d_all`, `lambda=(r/d)^2`, and
`ell=rho_n d/r`. On the R-safe cell:

\[
 r>0,\quad d\ge8r,\quad 0<\lambda\le1/64,
 \quad d\le B_{\rm all},\quad d\le8(x+y+r+\rho_n). \tag{R.1}
\]

1. **B.21--B.22 two-sample benchmark.** The D2 outcome/D1 covariate
   process event is uniform over the countable treatment difference core
   before inserting any fitted function. It yields
   `H_pi(m_0(X_{1:n}))<=K(r+w)^2`.
2. **B.23--B.24 objective comparison.** The repaired empirical bound (E.7)
   gives
   \[
    H_\pi(\widehat m)\le K\{(r+w)^2+\lambda(d+r+w)^2+\tau_n\},
   \]
   \[
    \|\widehat m-m_0\|_n
    \le K\{d+r+w+(d/r)w+\ell\}.
   \]
3. **B.25 calibration.** The process event is uniform before substituting
   `f=hat pi-g_pi`, so the random represented index is legal.
4. **B.26--B.27 denominator.** Conditional on D2, split
   `e_pi=(hat pi-g_pi)+(g_pi-pi_0)`. Apply uniform public-class processes to
   the first part and fixed-comparator concentration to the second. Reducing
   the fixed all-`z` endpoint gives `v_-/2<=D<=K_den`; the estimator's floor
   is always defined and is inactive on this event.
5. **B.28--B.29 signed identity and tail.** Direct substitution, the correct
   nested sigma-fields, and B.25 yield the displayed terms
   `bd`, `(bd/r)w`, and `(d/r)w^2`, with no O-specific object. Defining the
   clipped R output before writing B.29 makes the symbol change legitimate.
6. **B.30 absorption/integration.** From (R.1),
   `bd<=K(bx+y^2+q)`, `(bd/r)q<=K(bx+y^2+q)`, and
   `d/(nr)<=Kq`; `ell` follows identically. Termwise layer cake, clipping,
   and the `c_3n<1` case give
   \[
    \sup_{P\in\mathcal P(\Gamma)}
    E_P|\widehat\beta_R-\beta(P)|
    \le C_R\{q+bx+y^2\}. \tag{R.2}
   \]

## Selector assembly

On safe cells, the radius-independent algebra remains

\[
 T_{\rm selected}\le2W\le48X.
\]

Combining (O.2), (R.2), and the fallback (S.4) gives

\[
 \sup_{P\in\mathcal P(\Gamma)}
 E_P|\widehat\beta_\Gamma-\beta(P)|
 \le C_\rho^{\rm new}(q+X)
\]

for every fixed legal pair, every `n>=1`, and every budget tuple. Safe
equalities and cap equalities use weak inequalities; all-zero budgets retain
positive `r,d,lambda`; small `n` uses clipping rather than an empty tail
event.

## Replay verdict

The O and R proofs survive the corrected tuning and empirical radii with the
same theorem rate. Only fixed `rho` constants change. No stronger model,
class, variance, access, or quantifier assumption was introduced.

