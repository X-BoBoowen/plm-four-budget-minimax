# Termwise tail integration

## 1. Deterministic layer-cake lemma

Let \(0\le L\le6\). Suppose for every fixed \(z\in[1,Z]\),
\[
 \Pr\{L>A(z)\}\le K e^{-z},                         \tag{T.1}
\]
where \(A\) is nondecreasing and absolutely continuous. The events used for
different \(z\) need not be nested. Applying layer cake to the scalar random
variable \(L\), then using the generalized inverse of \(A\), gives
\[
 E L
 \le A(1)+K\int_1^Z e^{-z}A'(z)\,dz+6K e^{-Z}.     \tag{T.2}
\]
This uses only the pointwise probability statement (T.1), not a random choice
of \(z\) inside an empirical-process event.

For \(A_p(z)=Cz^{p/2}n^{-p/2}\), \(p>0\),
\[
\begin{aligned}
 A_p(1)+K\int_1^Z e^{-z}A_p'(z)\,dz
 &\le C_{p,K}n^{-p/2}\\
 &=C_{p,K}q^p,\qquad q=n^{-1/2}.                   \tag{T.3}
\end{aligned}
\]
The constant is bounded by a fixed incomplete-gamma integral and is
independent of \(n,\Gamma,P\).

## 2. O term table

Apply (T.2) to (O.10), with \(Z=c_\rho n\).

| Tail term | Power \(p\) | Integrated scale | Absorption |
|---|---:|---:|---|
| standalone \((d/r)w_z\) | 1 | would be \((d/r)q\) | absent from (O.10); no absorption claim is made |
| \(ad,x^2,r^2,\lambda d^2,\tau_n,\ell(a+r)\) | 0 | unchanged | (O.11)--(O.12) |
| \((1+a+d+x+r)w_z\) | 1 | coefficient times \(q\) | coefficients uniformly bounded |
| \((ad/r)w_z\) | 1 | \((ad/r)q\) | (O.13) |
| \(w_z^2\) | 2 | \(q^2\) | \(q^2\le q\) |
| \((d/r)w_z^2\) | 2 | \(d/(nr)\) | (O.13) |
| \(w_z^3\) | 3 | \(q^3\) | \(q^3\le q\) |
| \(\ell w_z\) | 1 | \(\ell q\) | O \(\ell\)-bound |

Thus the certified interval contributes at most
\[
 C_\rho(q+ay+x^2).                                  \tag{T.4}
\]

## 3. R term table

Apply the same lemma to (R.11).

| Tail term | Power \(p\) | Integrated scale | Absorption |
|---|---:|---:|---|
| standalone \((d/r)w_z\) | 1 | would be \((d/r)q\) | absent from (R.11); no absorption claim is made |
| \(bd,y^2,r^2,\lambda d^2,\tau_n,\ell(b+r)\) | 0 | unchanged | (R.12)--(R.13) |
| \((1+b+d+y+r)w_z\) | 1 | coefficient times \(q\) | coefficients uniformly bounded |
| \((bd/r)w_z\) | 1 | \((bd/r)q\) | (R.14) |
| \(w_z^2\) | 2 | \(q^2\) | \(q^2\le q\) |
| \((d/r)w_z^2\) | 2 | \(d/(nr)\) | (R.15) |
| \(w_z^3\) | 3 | \(q^3\) | \(q^3\le q\) |
| \(\ell w_z\) | 1 | \(\ell q\) | R \(\ell\)-bound |

The certified interval contributes at most
\[
 C_\rho(q+bx+y^2).                                  \tag{T.5}
\]

## 4. Low, high, and small-\(n\) ranges

- For \(0\le z<1\), layer cake starts at the deterministic threshold \(A(1)\);
  no unproved concentration statement below one is used.
- For \(z>Z=c_\rho n\), clipping gives \(L\le6\), and the remainder in (T.2)
  is at most \(6Ke^{-c_\rho n}\le C_\rho q\).
- If \(c_\rho n<1\), the certified interval is empty. Then
  \(q=n^{-1/2}>\sqrt{c_\rho}\), so the deterministic bound
  \(L\le6\le(6/\sqrt{c_\rho})q\) proves the required O and R conclusions.
- At the equality \(c_\rho n=1\), \(A(1)\) and the clipping remainder meet
  without overlap; the case is assigned once to the certified endpoint.

Therefore, after expectation,
\[
\begin{aligned}
 \sup_{P\in\mathcal P(\Gamma)}
 E_P|\widehat\beta_O-\beta(P)|
 &\le C_\rho(q+ay+x^2),\\
 \sup_{P\in\mathcal P(\Gamma)}
 E_P|\widehat\beta_R-\beta(P)|
 &\le C_\rho(q+bx+y^2).
\end{aligned}                                      \tag{T.6}
\]

No search non-hit, simultaneous-in-\(z\) event, or informal tail instruction is
used.
