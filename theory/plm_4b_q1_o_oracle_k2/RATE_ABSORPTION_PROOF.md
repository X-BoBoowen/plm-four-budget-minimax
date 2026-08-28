# O Rate-Absorption Proof

Status: `PROVED TERM BY TERM`.

Recall

\[
q=n^{-1/2},\quad x=a+s,\quad y=b+t,\quad r=\bar s,
\quad d=d_\pi.
\]

The elementary bounds used below are

\[
r\le C(s+h_n),\quad r\ge C_{rad}h_n,quad
h_n^2={\log(en)\over n}\le Cq,
\tag{1}
\]

\[
d\le K_d(y+r+\rho_n),\qquad d\le B_\pi,qquad
d\ge K_dr.
\tag{2}
\]

The first inequality in (2) remains true when the cap is active because a
minimum is no larger than either argument.

## Three dangerous absorptions

First,

\[
ad\le K_d(ay+ar+a\rho_n).
\]

If `h_n<=y`, then `ar<=C(as+ah_n)<=C(x^2+ay)`.  If `y<h_n`, O safety gives
`a<=x<=y<h_n`, hence `ar<=Ch_n^2<=Cq`.  Therefore

\[
ad\le C(q+ay+x^2).
\tag{3}
\]

Second, since `r sqrt(n)>=C_rad sqrt(log(en))>=C_rad`,

\[
{ad\over r\sqrt n}
\le C\left{ay+{a\over\sqrt n}
+{a\rho_n\over r\sqrt n}\right}
\le C(q+ay+x^2).
\tag{4}
\]

Third, the fixed cap and lower radius give

\[
{d\over nr}
\le {B_\pi\over nC_{rad}h_n}
\le Cq.
\tag{5}
\]

## Remaining deterministic terms

By (1), `r^2<=C(x^2+q)`.  Also

\[
\lambda_Od^2=K_\lambda r^2,
\tag{6}
\]

and

\[
\ell={n^{-6}d\over\sqrt{K_\lambda}r}
\le C{n^{-6}\over h_n}le Cq.
\tag{7}
\]

Because all budgets and `r` have the frozen envelope,
`tau_n+ell(a+r)<=Cq`.  Equations (3), (6), and (7) therefore give

\[
\mathcal R_0^O\le C(q+ay+x^2).
\tag{8}
\]

## Integrated confidence terms

For `p>0`, integration of a tail indexed by `z` sends
`(z/n)^p` to `Gamma(p+1)n^{-p}` up to a universal factor.  Hence the terms
of `R_z^O` have the following destinations.

| Tail term | Integral scale | Regime inequality | Final destination |
|---|---:|---|---|
| `(1+a+d+x+r)w_z` | `(1+a+d+x+r)q` | frozen envelopes | `Cq` |
| `(ad/r)w_z` | `ad/(r sqrt n)` | (4) | `C(q+ay+x^2)` |
| `w_z^2` | `1/n` | `q^2<=q` | `Cq` |
| `(d/r)w_z^2` | `d/(nr)` | (5) | `Cq` |
| `w_z^3` | `n^{-3/2}` | `n^{-3/2}<=q` | `Cq` |
| `ell w_z` | `ell q` | (7) | `Cq` |

The probability and clipping remainder `e^{-c_On}` is at most `Cq` after
adjusting the tuple-dependent constant.  No nonvanishing bounded coefficient
is discarded.

