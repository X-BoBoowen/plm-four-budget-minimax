> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-Q1-O-ORACLE-K2 Technical Review

Recommendation: `CORRECT UNDER THE FROZEN Q1/M1 O-SAFE QUANTIFIERS`.

## Independent normalization recalculation

For `r_T=P_1(Ta)-1`, the `f=0` slice of the adversary is
`sup_gamma |gamma r_T|`.  It equals zero at `r_T=0` and infinity otherwise.
At zero residual the scalar direction cancels, and bounded `f` makes the
remaining supremum finite for every finite `a`.  The equivalence is exact;
there is no hidden `tau_n` normalization error.

## Independent Borel-chart recalculation

The tie-broken largest-magnitude coordinate is Borel and nonzero whenever
`T != 0`.  Solving it gives

\[
a_j={n-\sum_{i\ne j}T_iq_i\over T_j}.
\]

Substitution returns the raw sum `n` exactly.  The chart is an affine
homeomorphism, so rational nonpivot coordinates are dense.  Countable
objective values and their infimum are Borel, and the first index within a
strictly positive tolerance is Borel.  Coercivity is supplied by the frozen
positive quadratic.  I find no interface gap.

## Independent danger-term recalculation

Using `d<=K_d(y+r+rho)`, `r>=C_rad h_n`, and `d<=B_pi`:

\[
ad\le C(ay+ar+a\rho)\le C(ay+x^2+q),
\]

where `ar` goes to `x^2+ay` when `h_n<=y` and to `q` when `y<h_n`.
Furthermore,

\[
{ad\over r\sqrt n}
\le C\{ay+a/\sqrt n+a\rho/(r\sqrt n)\}
\le C(ay+q),
\]

and

\[
{d\over nr}\le {B_\pi\over nC_{rad}h_n}\le Cq.
\]

These are the correct integrated destinations; boundedness alone is not
being used to erase a constant term.

## Strongest correctness attacks

1. **Active floor:** resolved by nonexpansiveness of `x -> max(v_-/2,x)`;
   floor inactivity is never assumed.
2. **Random fitted function:** uniform class events precede substitution.
3. **Weighted outcome noise:** weights are measurable with respect to
   `(D2,X_1:n,T_1:n)` and not D1 outcomes.
4. **Small samples:** if the exponential tail interval is empty, clipping and
   the lower bound on `q` cover the risk.
5. **All-zero treatment sample:** the hyperplane is empty but the frozen
   fallback is Borel and its mass is exponentially small from `E T^2>=v_-`.

No stronger assumption, retuning, or additional deterministic rate was
found.  The terminal-A correctness conditions are met.

