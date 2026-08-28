# Oracle Comparator Proof

Status: `PROVED; COMPARATOR IS NOT A LEARNER INPUT`.

Let

\[
u=T-\pi_0(X),\qquad v=E(u^2\mid X)\in[v_-,v_+],
\]

where the frozen model makes `v` constant, and define on D1

\[
D_O=P_1(Tu),\qquad (a_0)_i=u_i/D_O.
\]

## Denominator event

Because `E(Tu)=E(u^2)+E{pi_0(X)u}=v`, bounded Bernstein gives

\[
|D_O-v|\le C(w_z+w_z^2)
\tag{1}
\]

with failure at most `2e^{-z}`.  Choose the theorem endpoint
`c_O=c_O(B0,v_-)>0` so that the right side is at most `v_-/2` for
`z<=c_On`.  Then

\[
D_O\ge v_-/2,qquad P_1(Ta_0)=D_O/D_O=1.
\tag{2}
\]

Thus `a_0` is a valid proof comparator.  It uses the unknown `pi_0` and is
never supplied to or evaluated by the learner.

## Comparator objective

Let

\[
\delta_z=\bar s+w_z.
\]

The K0 multiplier and quadratic inequalities hold uniformly, before any
fitted substitution, for every represented `f in Delta G_mu`:

\[
|P_1(fu)|\le C\{\delta_z\|f\|_2+\delta_z^2\},
\tag{3}
\]

\[
P_1f^2\ge\|f\|_2^2-C\{\delta_z\|f\|_2+\delta_z^2\}.
\tag{4}
\]

Here (3) is legal because `E(u|X)=0`; it is established conditional on D1
covariates and then deconditioned.  Combining (2)-(4), and maximizing the
quadratic polynomial in `||f||_2`, gives

\[
H_\mu(a_0)le C\delta_z^2.
\tag{5}
\]

The same uniform event supplies (5) for the countable supremum.  No random
near-best approximation is inserted into (3)-(4), and no TAME theorem is
used.

Finally,

\[
\left\|a_0-{u\over v}\right\|_n
\le C|D_O-v|\le C(w_z+w_z^2),
\tag{6}
\]

using bounded `u` and (1).  This is the only oracle-denominator perturbation
in the later weight-edit ledger.

