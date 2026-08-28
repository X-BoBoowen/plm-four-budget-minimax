# P/O/M/\(ab\) All-\(n\) Splice Audit

Put \(q=n^{-1/2}\), \(w=s\wedge t\), and

\[
c_{q,\rho}^\star=\frac{3d_\rho^\star}{8}>0.
\]

To respect the accepted K0 authority, also put

\[
\lambda_\rho=\min\left\{1,\frac{192c_{\rm rad}}{23}\right\}>0.
\]

K0 already certified that the finite-family P/O/M target constants pay \(\lambda_\rho,\lambda_\rho,\lambda_\rho^2\), respectively. K1 does not re-prove or alter that result; it carries those controlling constants into the scalar splice.

The scalar certificate gives \(\mathcal R\ge c_{q,\rho}^\star q\) for every integer \(n\ge1\) and every declared budget cell.

## P branch

- If \(s^2<q\), then \(P=s(b\wedge s)\le s^2<q\).
- If \(n<16\), then \(P\le1<4q\) because \(n\le15\).
- If \(n\ge16\) and \(s^2\ge q\), including equality, the existing finite P branch is designated.

Thus the scalar branches yield \(\mathcal R\ge(c_{q,\rho}^\star/4)P\), and the controlling K0-compatible constant is

\[
c_{P,\rho}^\star=
\min\left\{\frac{\lambda_\rho m_\rho}{4096v_-},
\frac{3d_\rho^\star}{32}\right\}>0.
\]

## O branch

- If \(t^2<q\), then \(O=t(a\wedge t)\le t^2<q\).
- If \(n<16\), then \(O\le1<4q\).
- If \(n\ge16\) and \(t^2\ge q\), including equality, the existing finite O branch applies.

Hence

\[
c_{O,\rho}^\star=
\min\left\{
\frac{\lambda_\rho m_\rho}{8192(v_-+m_\rho^2/16)},
\frac{3d_\rho^\star}{32}
\right\}>0.
\]

## M branch

- If \(w^2<q\), then \(M=w^2<q\).
- If \(n<16\), then \(M\le1<4q\).
- If \(n\ge16\) and \(w^2\ge q\), including equality, the finite M branch applies.

Therefore

\[
c_{M,\rho}^\star=
\min\left\{
\frac{\lambda_\rho^2m_\rho}{8192(v_-+m_\rho^2/16)},
\frac{c_{q,\rho}^\star}{4}
\right\}>0.
\]

## \(ab\) branch

- If \(ab=0\), the desired component is zero.
- If \(n<16\), then \(ab\le1<4q\).
- If \(n\ge16\) and \(a^2+b^2<q\), then \(2ab\le a^2+b^2<q\), so \(ab<q/2\).
- Equality \(a^2+b^2=q\) belongs to the existing finite branch; it is not double-counted.

The conservative scalar factor \(c_{q,\rho}^\star/4=3d_\rho^\star/32\) is valid in both scalar cases, so

\[
c_{ab,\rho}^\star=
\min\left\{\frac{3m_\rho}{16384v_-},
\frac{3d_\rho^\star}{32}\right\}>0.
\]

## Small-\(n\) and equality table

| Boundary | Assigned branch | Exact reason |
|---|---|---|
| \(n=1,2,15\) | scalar small-\(n\) | \(1<4q\) for \(n<16\) |
| \(n=16\), component budget below \(q\) | scalar small-budget | strict budget inequality |
| \(n=16\), component budget equal to \(q\) | finite main | equality is assigned to the \(\ge\) branch once |
| \(n=16\), component budget above \(q\) | finite main | finite condition holds |
| \(n>16\), component budget below \(q\) | scalar small-budget | component \(<q\) |
| all-zero budgets | scalar \(q\) lower; component claims are zero | singleton pair has zero approximation and positive-radius complexity |

No program failure, timeout, or search non-hit is used to allocate a branch.

## Maximum-to-sum assembly

Let the five revised component constants be \(c_{q,\rho}^\star,c_{ab,\rho}^\star,c_{M,\rho}^\star,c_{O,\rho}^\star,c_{P,\rho}^\star\), and let their minimum be \(c_{\min,\rho}^\star\). Each is the minimum of finitely many strictly positive fixed-\(\rho\) numbers, so \(c_{\min,\rho}^\star>0\).

The existing deterministic facts remain untouched:

\[
\mathcal R\ge\max\{c_q^\star q,c_{ab}^\star ab,c_M^\star M,c_O^\star O,c_P^\star P\},
\]

the maximum is at least one fifth of the sum, and

\[
ab+M+O+P\le X\le2(ab+M+O+P).
\]

Therefore

\[
\mathcal R\ge\frac{c_{\min,\rho}^\star}{10}(q+X).
\]

Only fixed constants can decrease: the accepted K0 factors are already fixed in \(\rho\), and K1 adds only the target cap to the scalar factor. The \(q,P,O,M,ab\) exponents, maximum-to-sum factor, native access, and quantifier order do not change. Every displayed constant depends only on fixed \(\rho\), never on \(n,a,s,b,t,\Gamma,P\).

Verdict: every named all-\(n\) splice is exhaustive and remains valid after the target cap.
