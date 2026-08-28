# TAME O Reduction

## Registered cell

Assume the frozen O eligibility conditions:

\[
x=a+s\le y=b+t,qquad y\ge K_{edge}h_n,qquad
\bar s\le C_T^{-1}.
\]

On the measurable-ERM good event from `INITIAL_ERM_LEMMA.md`,

\[
\|\widehat\pi-\pi_0\|_2\le K_{fit}y=:\delta_\pi,
\]

while `hat_mu in G_mu` and
`||hat_mu-mu0||<=C(x+h_n)`. The HCS bridge gives
`G_mu in HCS(bar_s;n,nu_x)`.

Because `s<=x<=y` and `h_n<=y/K_edge`, the frozen

\[
\lambda_O=(\bar s/\delta_\pi)^2
\]

is finite and bounded by a universal constant no larger than one after the
pre-frozen constants are ordered.

## Substitution into Theorem 3.1

Choose `g in G_mu` with `||g-mu0||<=a+eta` and let `eta downarrow0`. Then

\[
\|g-\widehat\mu\|_2^2
\le C\{x^2+h_n^2\}.
\]

The non-tail part of (3.2) is therefore at most

\[
C\{a y+x^2+h_n^2+\bar s^2\}
\le C\{T_\mu+q\}.
\]

For confidence variable `z`, the remaining term is

\[
C\sqrt{z/n}(y+a)+Cz/n.
\]

The efficient influence average is a bounded mean-zero average and has
expected absolute size `O(q)`.

## Event accounting

- The fixed initial-fit event fails with probability
  `<=C exp(-c n y^2)`, which is `O(n^{-K})` by O eligibility and a fixed
  sufficiently large `K_edge`.
- The HCS event contributes `exp(-n bar_s^2)<=1/n`.
- Theorem 3.1 supplies `2 exp(-z)` up to `z=n/C_T`.
- Final clipping bounds loss by `6` on all complementary events.

The independent integration in `TAIL_INTEGRATION_LEMMA.md` consequently gives

\[
E|\widehat\theta_O-\beta_0|\le C(q+T_\mu)
\]

*conditional on* the literal Theorem 3.1 statement being applicable to the
frozen approximate weight minimizer and on the measurable-ERM interface.

## Source-proof limitation

The public v1 source states (3.2) but does not include the promised proof with
explicit `lambda` dependence. Hence the precise admissible multiplicative
constant in `lambda asy (...)^2` cannot be audited from the source package.
The above is a statement-level reduction, not an independent proof of TAME.

## Disposition

`O REDUCTION SURVIVES AS A CONDITIONAL STATEMENT-LEVEL REDUCTION`.

